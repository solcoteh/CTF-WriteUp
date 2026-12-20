#!/usr/bin/env python3
"""Static solver for DrWeb CTF challenge ABitConfused.

No third-party packages are required. The executable is parsed as a PE/CLI image;
no code from the challenge is executed.
"""
from __future__ import annotations
import argparse, base64, csv, hashlib, json, pathlib, re, struct, sys, zlib
from dataclasses import dataclass

# ------------------------------ PE / CLI parsing ------------------------------
class PECLI:
    def __init__(self, path: pathlib.Path):
        self.path = pathlib.Path(path)
        self.data = self.path.read_bytes()
        self.size = len(self.data)
        self._parse_pe()
        self._parse_metadata()
        self._parse_tables()

    def u16(self, off): return struct.unpack_from('<H', self.data, off)[0]
    def u32(self, off): return struct.unpack_from('<I', self.data, off)[0]

    def _parse_pe(self):
        b = self.data
        if b[:2] != b'MZ': raise ValueError('Not an MZ/PE file')
        pe = self.u32(0x3c)
        if b[pe:pe+4] != b'PE\0\0': raise ValueError('PE signature missing')
        coff = pe + 4
        self.machine = self.u16(coff)
        nsec = self.u16(coff+2)
        opt_size = self.u16(coff+16)
        opt = coff+20
        magic = self.u16(opt)
        if magic != 0x10b: raise ValueError(f'Expected PE32, got optional-header magic {magic:#x}')
        dd = opt+96
        self.image_base = self.u32(opt+28)
        self.sections=[]
        for i in range(nsec):
            o=opt+opt_size+i*40
            name=b[o:o+8].rstrip(b'\0').decode('ascii','replace')
            vsize,va,rsize,rptr=struct.unpack_from('<IIII',b,o+8)
            self.sections.append((name,va,vsize,rptr,rsize))
        clr_rva,clr_size=struct.unpack_from('<II',b,dd+14*8)
        self.clr_rva,self.clr_size=clr_rva,clr_size
        clr=self.rva2off(clr_rva)
        cb,major,minor,meta_rva,meta_size,flags,entry=struct.unpack_from('<IHHIIII',b,clr)
        self.clr_header={'cb':cb,'major':major,'minor':minor,'metadata_rva':meta_rva,
                         'metadata_size':meta_size,'flags':flags,'entrypoint_token':entry}
        self.metadata_off=self.rva2off(meta_rva)

    def rva2off(self,rva):
        for name,va,vs,rp,rs in self.sections:
            if va <= rva < va+max(vs,rs): return rp+(rva-va)
        if rva < 0x2000: return rva
        raise ValueError(f'RVA not in section: {rva:#x}')

    def _parse_metadata(self):
        b=self.data; mo=self.metadata_off
        sig,major,minor,res=struct.unpack_from('<IHHI',b,mo)
        if sig != 0x424a5342: raise ValueError('CLI metadata signature BSJB not found')
        ver_len=self.u32(mo+12)
        self.metadata_version=b[mo+16:mo+16+ver_len].rstrip(b'\0').decode('ascii','replace')
        pos=(mo+16+ver_len+3)&~3
        flags,nstreams=struct.unpack_from('<HH',b,pos); pos+=4
        self.streams={}
        for _ in range(nstreams):
            off,size=struct.unpack_from('<II',b,pos); pos+=8
            end=b.index(b'\0',pos)
            name=b[pos:end].decode('ascii')
            pos=(end+4)&~3
            self.streams[name]=(mo+off,size)
        for required in ('#~','#Strings','#US','#Blob'):
            if required not in self.streams: raise ValueError(f'Metadata stream {required} missing')

    # ECMA-335 table schemas; this file uses the tables listed below.
    CODED={
      'TypeDefOrRef':(2,[2,1,27]), 'HasConstant':(2,[4,8,23]),
      'HasCustomAttribute':(5,[6,4,1,2,8,9,10,0,14,23,20,17,26,27,32,35,38,39,40,42,44,43]),
      'HasFieldMarshal':(1,[4,8]), 'HasDeclSecurity':(2,[2,6,32]),
      'MemberRefParent':(3,[2,1,26,6,27]), 'HasSemantics':(1,[20,23]),
      'MethodDefOrRef':(1,[6,10]), 'MemberForwarded':(1,[4,6]),
      'Implementation':(2,[38,35,39]), 'CustomAttributeType':(3,[None,None,6,10,None]),
      'ResolutionScope':(2,[0,26,35,1]), 'TypeOrMethodDef':(1,[2,6])}
    SCHEMAS={
      0:['u2','str','guid','guid','guid'], 1:['c:ResolutionScope','str','str'],
      2:['u4','str','str','c:TypeDefOrRef','t:4','t:6'], 3:['t:4'],
      4:['u2','str','blob'], 5:['t:6'], 6:['u4','u2','u2','str','blob','t:8'],
      7:['t:8'], 8:['u2','u2','str'], 9:['t:2','c:TypeDefOrRef'],
      10:['c:MemberRefParent','str','blob'], 11:['u2','c:HasConstant','blob'],
      12:['c:HasCustomAttribute','c:CustomAttributeType','blob'], 13:['c:HasFieldMarshal','blob'],
      14:['u2','c:HasDeclSecurity','blob'], 15:['u2','u4','t:2'], 16:['u4','t:4'],
      17:['blob'], 18:['t:2','t:20'], 19:['t:20'], 20:['u2','str','c:TypeDefOrRef'],
      21:['t:2','t:23'], 22:['t:23'], 23:['u2','str','blob'],
      24:['u2','t:6','c:HasSemantics'], 25:['t:2','c:MethodDefOrRef','c:MethodDefOrRef'],
      26:['str'], 27:['blob'], 28:['u2','c:MemberForwarded','str','t:26'],
      29:['u4','t:4'], 30:['u4','u4'], 31:['u4'],
      32:['u4','u2','u2','u2','u2','u4','blob','str','str'], 33:['u4'],
      34:['u4','u4','u4'], 35:['u2','u2','u2','u2','u4','blob','str','str','blob'],
      36:['u4','t:35'], 37:['u4','u4','u4','t:35'], 38:['u4','str','blob'],
      39:['u4','u4','str','str','c:Implementation'], 40:['u4','u4','str','c:Implementation'],
      41:['t:2','t:2'], 42:['u2','u2','c:TypeOrMethodDef','str'],
      43:['c:MethodDefOrRef','blob'], 44:['t:42','c:TypeDefOrRef']}

    def _parse_tables(self):
        off,size=self.streams['#~']
        reserved,major,minor,heap_sizes,reserved2=struct.unpack_from('<IBBBB',self.data,off)
        valid,sortedmask=struct.unpack_from('<QQ',self.data,off+8)
        p=off+24; self.rows={}
        for tid in range(64):
            if (valid>>tid)&1:
                self.rows[tid]=self.u32(p); p+=4
        self.heap_sizes=heap_sizes
        self.str_index_size=4 if heap_sizes&1 else 2
        self.guid_index_size=4 if heap_sizes&2 else 2
        self.blob_index_size=4 if heap_sizes&4 else 2
        def table_size(t): return 2 if self.rows.get(t,0)<65536 else 4
        def coded_size(key):
            bits,tabs=self.CODED[key]
            mx=max([self.rows.get(t,0) for t in tabs if t is not None] or [0])
            return 2 if mx < (1<<(16-bits)) else 4
        def col_size(c):
            if c=='u2':return 2
            if c=='u4':return 4
            if c=='str':return self.str_index_size
            if c=='guid':return self.guid_index_size
            if c=='blob':return self.blob_index_size
            if c.startswith('t:'):return table_size(int(c[2:]))
            if c.startswith('c:'):return coded_size(c[2:])
            raise ValueError(c)
        self.col_size=col_size
        self.table_starts={}; cur=p
        for tid in sorted(self.rows):
            if tid not in self.SCHEMAS: raise ValueError(f'No schema for metadata table {tid}')
            schema=self.SCHEMAS[tid]
            row_len=sum(col_size(c) for c in schema)
            self.table_starts[tid]=(cur,row_len,schema)
            cur += row_len*self.rows[tid]
        self._table_end=cur

    def table_row(self,tid,rid):
        if rid<1 or rid>self.rows.get(tid,0): raise IndexError((tid,rid))
        start,row_len,schema=self.table_starts[tid]
        p=start+(rid-1)*row_len; out=[]
        for c in schema:
            n=self.col_size(c)
            out.append((c,int.from_bytes(self.data[p:p+n],'little')))
            p+=n
        return out

    def heap_string(self,idx):
        if idx==0:return ''
        off,size=self.streams['#Strings']
        end=self.data.index(b'\0',off+idx,off+size)
        return self.data[off+idx:end].decode('utf-8','replace')

    def heap_blob(self,idx):
        if idx==0:return b''
        off,size=self.streams['#Blob']; p=off+idx
        n,k=self._compressed_uint(p)
        return self.data[p+k:p+k+n]

    def _compressed_uint(self,p):
        x=self.data[p]
        if x<0x80:return x,1
        if x<0xc0:return ((x&0x3f)<<8)|self.data[p+1],2
        return ((x&0x1f)<<24)|(self.data[p+1]<<16)|(self.data[p+2]<<8)|self.data[p+3],4

    def user_strings(self):
        off,size=self.streams['#US']; p=off+1; end=off+size; out=[]
        while p<end:
            try:n,k=self._compressed_uint(p)
            except Exception:break
            if n<=0 or p+k+n>end:break
            raw=self.data[p+k:p+k+n-1]
            out.append(raw.decode('utf-16le','replace'))
            p += k+n
        return out

    def method_body(self,mid):
        r=self.table_row(6,mid); rva=r[0][1]
        if not rva: raise ValueError(f'MethodDef {mid} has no IL body')
        off=self.rva2off(rva); fmt=self.data[off]&3
        if fmt==2:
            hdr=1; code_size=self.data[off]>>2; flags=2; local_sig=0
        elif fmt==3:
            flagsz=self.u16(off); flags=flagsz&0x0fff; hdr=((flagsz>>12)&0xf)*4
            code_size=self.u32(off+4); local_sig=self.u32(off+8) if hdr>=12 else 0
        else: raise ValueError(f'Invalid method header at {off:#x}')
        return self.data[off+hdr:off+hdr+code_size],rva,local_sig

    def method_name(self,mid): return self.heap_string(self.table_row(6,mid)[3][1])
    def field_name(self,fid): return self.heap_string(self.table_row(4,fid)[1][1])

    def memberref_name(self,token):
        tid=(token>>24)&0xff; rid=token&0xffffff
        if tid!=0x0a:return ''
        r=self.table_row(10,rid); parent=r[0][1]; tag=parent&7; pr=parent>>3
        if tag==1: # TypeRef
            tr=self.table_row(1,pr)
            typ=self.heap_string(tr[2][1])+'.'+self.heap_string(tr[1][1])
        elif tag==0:
            td=self.table_row(2,pr); typ=self.heap_string(td[2][1])+'.'+self.heap_string(td[1][1])
        else: typ=f'parent-tag-{tag}-row-{pr}'
        return typ+'::'+self.heap_string(r[1][1])

# --------------------------------- IL decoder ---------------------------------
OPS={
0x00:('nop',''),0x02:('ldarg.0',''),0x03:('ldarg.1',''),0x04:('ldarg.2',''),0x05:('ldarg.3',''),
0x06:('ldloc.0',''),0x07:('ldloc.1',''),0x08:('ldloc.2',''),0x09:('ldloc.3',''),
0x0a:('stloc.0',''),0x0b:('stloc.1',''),0x0c:('stloc.2',''),0x0d:('stloc.3',''),
0x0e:('ldarg.s','u1'),0x0f:('ldarga.s','u1'),0x10:('starg.s','u1'),0x11:('ldloc.s','u1'),0x12:('ldloca.s','u1'),0x13:('stloc.s','u1'),
0x14:('ldc.i4.0',''),0x15:('ldc.i4.1',''),0x16:('ldc.i4.2',''),0x17:('ldc.i4.3',''),0x18:('ldc.i4.4',''),0x19:('ldc.i4.5',''),0x1a:('ldc.i4.6',''),0x1b:('ldc.i4.7',''),0x1c:('ldc.i4.8',''),0x1d:('ldc.i4.m1',''),0x1e:('ldc.i4.s','i1'),0x20:('ldc.i4','i4'),
0x25:('dup',''),0x26:('pop',''),0x28:('call','tok'),0x2a:('ret',''),0x2b:('br.s','br1'),0x2c:('brfalse.s','br1'),0x2d:('brtrue.s','br1'),0x38:('br','br4'),0x39:('brfalse','br4'),0x3a:('brtrue','br4'),
0x45:('switch','switch'),0x58:('add',''),0x59:('sub',''),0x5a:('mul',''),0x5b:('div',''),0x5c:('div.un',''),0x5f:('and',''),0x60:('or',''),0x61:('xor',''),0x62:('shl',''),0x63:('shr',''),0x64:('shr.un',''),0x65:('neg',''),0x66:('not',''),
0x67:('conv.i1',''),0x68:('conv.i2',''),0x69:('conv.i4',''),0x6a:('conv.i8',''),0x6d:('conv.u4',''),0x6f:('callvirt','tok'),0x72:('ldstr','tok'),0x73:('newobj','tok'),0x74:('castclass','tok'),0x75:('isinst','tok'),0x7a:('throw',''),0x7b:('ldfld','tok'),0x7d:('stfld','tok'),0x7e:('ldsfld','tok'),0x7f:('ldsflda','tok'),0x80:('stsfld','tok'),
0x8c:('box','tok'),0x8d:('newarr','tok'),0x8e:('ldlen',''),0x90:('ldelem.i1',''),0x91:('ldelem.u1',''),0x92:('ldelem.i2',''),0x93:('ldelem.u2',''),0x94:('ldelem.i4',''),0x95:('ldelem.u4',''),0x96:('ldelem.i8',''),0x9a:('ldelem.ref',''),0x9c:('stelem.i1',''),0x9e:('stelem.i4',''),0xa2:('stelem.ref',''),0xa3:('ldelem','tok'),0xa4:('stelem','tok'),0xa5:('unbox.any','tok'),
0xd0:('ldtoken','tok'),0xdd:('leave','br4'),0xde:('leave.s','br1'),
0xfe01:('ceq',''),0xfe02:('cgt',''),0xfe03:('cgt.un',''),0xfe04:('clt',''),0xfe06:('ldftn','tok'),0xfe09:('ldarg','u2'),0xfe0c:('ldloc','u2'),0xfe0d:('ldloca','u2'),0xfe0e:('stloc','u2'),0xfe16:('constrained.','tok'),0xfe1a:('rethrow','')}

def decode_il(code):
    p=0
    while p<len(code):
        start=p; op=code[p]; p+=1
        if op==0xfe: op=0xfe00|code[p]; p+=1
        if op not in OPS: raise ValueError(f'Unsupported opcode {op:#x} at IL_{start:04x}')
        name,fmt=OPS[op]; arg=None
        if fmt=='u1': arg=code[p]; p+=1
        elif fmt=='i1': arg=struct.unpack_from('<b',code,p)[0]; p+=1
        elif fmt=='u2': arg=struct.unpack_from('<H',code,p)[0]; p+=2
        elif fmt=='i4': arg=struct.unpack_from('<i',code,p)[0]; p+=4
        elif fmt=='tok': arg=struct.unpack_from('<I',code,p)[0]; p+=4
        elif fmt=='br1': arg=struct.unpack_from('<b',code,p)[0]; p+=1; arg=p+arg
        elif fmt=='br4': arg=struct.unpack_from('<i',code,p)[0]; p+=4; arg=p+arg
        elif fmt=='switch':
            n=struct.unpack_from('<I',code,p)[0]; p+=4
            ds=struct.unpack_from('<'+'i'*n,code,p) if n else (); p+=4*n
            base=p; arg=[base+x for x in ds]
        yield start,name,arg

def as_i32(x):
    x &= 0xffffffff
    return x if x<0x80000000 else x-0x100000000

def extract_static_fields(pe: PECLI):
    """Interpret the simple constant stores in the module .cctor (MethodDef 3)."""
    code,_,_=pe.method_body(3)
    stack=[]; fields={}
    for off,name,arg in decode_il(code):
        if name.startswith('ldc.i4.'):
            v=-1 if name=='ldc.i4.m1' else int(name.split('.')[-1]); stack.append(v)
        elif name in ('ldc.i4','ldc.i4.s'): stack.append(arg)
        elif name=='ldftn': stack.append(('fn',arg))
        elif name=='newobj':
            # The first cctor instruction constructs the identity delegate (Func<int,int>).
            stack.clear(); stack.append(('identity-delegate',arg))
        elif name=='stsfld':
            fid=arg&0xffffff
            if stack: fields[fid]=stack.pop()
        elif name=='nop': pass
        elif name=='call': pass
        elif name=='ret': break
    return fields

def extract_compressed_blob(pe: PECLI, fields):
    """Interpret MethodDef #2 until it has written the 1120-byte compressed blob."""
    code,_,_=pe.method_body(2)
    locals_=[None]*512; stack=[]; static={}; arg0=1120; writes=0
    for off,name,arg in decode_il(code):
        if name=='nop': continue
        if name.startswith('ldc.i4.'):
            v=-1 if name=='ldc.i4.m1' else int(name.split('.')[-1]); stack.append(v)
        elif name in ('ldc.i4','ldc.i4.s'): stack.append(arg)
        elif name=='ldarg':
            if arg!=0: raise ValueError('Unexpected MethodDef #2 argument index')
            stack.append(arg0)
        elif name=='ldloc': stack.append(locals_[arg])
        elif name=='stloc': locals_[arg]=stack.pop()
        elif name=='ldsfld':
            fid=arg&0xffffff
            if fid==1: stack.append(static.get(1))
            elif fid==9838: stack.append('identity-delegate')
            else: stack.append(fields[fid])
        elif name=='stsfld': static[arg&0xffffff]=stack.pop()
        elif name=='newarr':
            length=stack.pop(); stack.append(bytearray(length))
        elif name=='stelem.i1':
            value=stack.pop(); index=stack.pop(); arr=stack.pop()
            arr[index]=value&0xff; writes+=1
            if writes==1120:
                blob=static[1]
                if len(blob)!=1120: raise ValueError(f'Compressed buffer length is {len(blob)}, expected 1120')
                return bytes(blob)
        elif name=='add':
            y=stack.pop(); x=stack.pop(); stack.append(as_i32(x+y))
        elif name=='sub':
            y=stack.pop(); x=stack.pop(); stack.append(as_i32(x-y))
        elif name=='div':
            y=stack.pop(); x=stack.pop()
            if y==0: raise ZeroDivisionError('division by zero in IL')
            stack.append(as_i32(int(x/y))) # signed division truncates toward zero
        elif name=='call':
            target=arg
            if target==0x06000005: # MethodDef #5 is a one-argument identity helper
                x=stack.pop(); stack.append(x)
            elif pe.memberref_name(target)=='System.Math::Abs':
                x=stack.pop(); stack.append(abs(x))
            else:
                raise ValueError(f'Unexpected call in blob initializer at IL_{off:04x}: {pe.memberref_name(target) or hex(target)}')
        elif name=='callvirt':
            target=pe.memberref_name(arg)
            if target.endswith('::Invoke'):
                x=stack.pop(); delegate=stack.pop()
                if delegate!='identity-delegate': raise ValueError('Unexpected delegate used by blob initializer')
                stack.append(x)
            else: raise ValueError(f'Unexpected callvirt in blob initializer at IL_{off:04x}: {target}')
        else:
            raise ValueError(f'Unsupported instruction in blob initializer at IL_{off:04x}: {name}')
    raise ValueError(f'Only {writes} compressed-byte assignments were recovered')

def decrypt_blob_string(blob: bytes, caller_method_name: str, offset: int, length: int) -> str:
    """Reimplementation of MethodDef #1's call-site-dependent string routine.

    Method #1 gets the immediate caller's metadata name from StackTrace frame 1,
    hashes its default-encoded bytes with FNV-1a, applies the two IL mixing steps,
    adds that result to the supplied offset, and decodes the selected UTF-8 slice.
    The first string parameter in the original signature is unused.
    """
    h = as_i32(0x811C9DC5)
    # The observed caller names are ASCII Base64 strings, so ASCII reproduces
    # Encoding.Default for the relevant bytes regardless of Windows code page.
    for value in caller_method_name.encode('ascii'):
        h = as_i32((h ^ value) * 16777619)
    h = as_i32(h + (h << 13))
    h = as_i32(h ^ (h >> 7))  # arithmetic shift, matching CIL 'shr'
    start = as_i32(offset + h)
    if start < 0 or start + length > len(blob):
        raise ValueError(f'Decrypted slice [{start}, {start+length}) is outside blob')
    return blob[start:start+length].decode('utf-8')

def extract_random_ranges(pe: PECLI, fields):
    """Find all Random.Next(min,max) sites in MethodDef #12."""
    code,_,_=pe.method_body(12)
    ins=list(decode_il(code)); ranges=[]
    for i,(off,name,arg) in enumerate(ins):
        if name!='callvirt' or pe.memberref_name(arg)!='System.Random::Next': continue
        prev=ins[i-2:i]
        if len(prev)!=2 or any(x[1]!='ldsfld' for x in prev):
            raise ValueError(f'Random.Next at IL_{off:04x} does not have two static bounds')
        lo=fields[prev[0][2]&0xffffff]; hi=fields[prev[1][2]&0xffffff]
        if not isinstance(lo,int) or not isinstance(hi,int): raise ValueError('Random bound is not a constant')
        ranges.append((lo,hi,off))
    if len(ranges)!=138:
        raise ValueError(f'Expected 138 Random.Next calls in MethodDef #12, found {len(ranges)}')
    return ranges

def reconstruct_flag(ranges):
    if len(ranges)%2: raise ValueError('Random.Next call count must be even')
    chars=[]; rows=[]
    for i in range(0,len(ranges),2):
        lo1,hi1,off1=ranges[i]; lo2,hi2,off2=ranges[i+1]
        for lo,hi in ((lo1,hi1),(lo2,hi2)):
            if lo%16!=0 or hi-lo!=15 or ((hi-1)>>4)!=(lo>>4):
                raise ValueError(f'Range [{lo},{hi}) is not confined to one 16-value bucket')
        high=(lo1>>4)&0xf
        low=(lo2>>4)&0xf
        ch=(high<<4)|low
        chars.append(chr(ch))
        rows.append({'index':i//2,'min_1':lo1,'max_1_exclusive':hi1,'min_2':lo2,'max_2_exclusive':hi2,
                     'high_nibble':high,'low_nibble':low,'byte_hex':f'{ch:02x}','character':chr(ch),
                     'il_offset_1':f'0x{off1:04x}','il_offset_2':f'0x{off2:04x}'})
    return ''.join(chars),rows

def main():
    ap=argparse.ArgumentParser(description='Static solver for ABitConfused / DrWeb CTF')
    ap.add_argument('exe',help='Path to DearApplicants_10.exe')
    ap.add_argument('-o','--output',default='abitconfused_output',help='Directory for extracted evidence')
    args=ap.parse_args()
    exe=pathlib.Path(args.exe); out=pathlib.Path(args.output); out.mkdir(parents=True,exist_ok=True)
    pe=PECLI(exe)
    fields=extract_static_fields(pe)
    compressed=extract_compressed_blob(pe,fields)
    try: decompressed=zlib.decompress(compressed,-15)
    except zlib.error as e: raise SystemExit(f'Deflate decompression failed: {e}')
    ranges=extract_random_ranges(pe,fields)
    flag,range_rows=reconstruct_flag(ranges)
    digest=hashlib.sha256(pe.data).hexdigest()
    meta={
      'input_file':exe.name,'file_size':pe.size,'sha256':digest,
      'machine':hex(pe.machine),'image_base':hex(pe.image_base),'sections':[{'name':s[0],'virtual_address':hex(s[1]),'virtual_size':s[2],'raw_pointer':hex(s[3]),'raw_size':s[4]} for s in pe.sections],
      'clr_header':pe.clr_header,'metadata_version':pe.metadata_version,
      'metadata_streams':{k:{'file_offset':hex(v[0]),'size':v[1]} for k,v in pe.streams.items()},
      'table_counts':{str(k):v for k,v in pe.rows.items()},
      'module_field_count':9838,'static_field_constants_recovered':len(fields),
      'compressed_blob_length':len(compressed),'decompressed_blob_length':len(decompressed),
      'random_next_calls':len(ranges),'random_pairs':len(range_rows),'flag_length':len(flag),'flag':flag
    }
    (out/'compressed_blob.bin').write_bytes(compressed)
    (out/'decompressed_blob.bin').write_bytes(decompressed)
    (out/'decompressed_strings.txt').write_text(decompressed.decode('utf-8','replace'),encoding='utf-8')
    (out/'user_strings.txt').write_text('\n'.join(pe.user_strings())+'\n',encoding='utf-8')
    (out/'flag.txt').write_text(flag+'\n',encoding='utf-8')
    (out/'summary.json').write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    with (out/'random_ranges.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(range_rows[0].keys())); w.writeheader(); w.writerows(range_rows)
    with (out/'module_static_fields.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['FieldDef RID','Metadata name','Value'])
        for fid,val in sorted(fields.items()): w.writerow([fid,pe.field_name(fid),val if isinstance(val,int) else repr(val)])
    print(f'[+] PE32/.NET metadata version: {pe.metadata_version}')
    print(f'[+] SHA-256: {digest}')
    print(f'[+] module static field values recovered: {len(fields)}')
    print(f'[+] compressed bytes: {len(compressed)} -> Deflate raw bytes: {len(decompressed)}')
    print(f'[+] Random.Next calls: {len(ranges)} -> pairs: {len(range_rows)}')
    print(f'[+] FLAG: {flag}')
    print(f'[+] Evidence written to: {out.resolve()}')

if __name__=='__main__': main()
