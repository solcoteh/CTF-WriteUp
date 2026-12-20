typedef unsigned char   undefined;

typedef unsigned char    bool;
typedef unsigned char    byte;
typedef unsigned char    dwfenc;
typedef unsigned int    dword;
typedef unsigned long    qword;
typedef unsigned int    uint;
typedef unsigned long    ulong;
typedef unsigned char    undefined1;
typedef unsigned short    undefined2;
typedef unsigned int    undefined4;
typedef unsigned long    undefined8;
typedef unsigned short    ushort;
typedef unsigned short    word;
typedef struct eh_frame_hdr eh_frame_hdr, *Peh_frame_hdr;

struct eh_frame_hdr {
    byte eh_frame_hdr_version; // Exception Handler Frame Header Version
    dwfenc eh_frame_pointer_encoding; // Exception Handler Frame Pointer Encoding
    dwfenc eh_frame_desc_entry_count_encoding; // Encoding of # of Exception Handler FDEs
    dwfenc eh_frame_table_encoding; // Exception Handler Table Encoding
};

typedef struct NoteGnuPropertyElement_4 NoteGnuPropertyElement_4, *PNoteGnuPropertyElement_4;

struct NoteGnuPropertyElement_4 {
    dword prType;
    dword prDatasz;
    byte data[4];
};

typedef struct fde_table_entry fde_table_entry, *Pfde_table_entry;

struct fde_table_entry {
    dword initial_loc; // Initial Location
    dword data_loc; // Data location
};

typedef void _IO_lock_t;

typedef struct _IO_marker _IO_marker, *P_IO_marker;

typedef struct _IO_FILE _IO_FILE, *P_IO_FILE;

typedef long __off_t;

typedef long __off64_t;

typedef ulong size_t;

struct _IO_FILE {
    int _flags;
    char *_IO_read_ptr;
    char *_IO_read_end;
    char *_IO_read_base;
    char *_IO_write_base;
    char *_IO_write_ptr;
    char *_IO_write_end;
    char *_IO_buf_base;
    char *_IO_buf_end;
    char *_IO_save_base;
    char *_IO_backup_base;
    char *_IO_save_end;
    struct _IO_marker *_markers;
    struct _IO_FILE *_chain;
    int _fileno;
    int _flags2;
    __off_t _old_offset;
    ushort _cur_column;
    char _vtable_offset;
    char _shortbuf[1];
    _IO_lock_t *_lock;
    __off64_t _offset;
    void *__pad1;
    void *__pad2;
    void *__pad3;
    void *__pad4;
    size_t __pad5;
    int _mode;
    char _unused2[20];
};

struct _IO_marker {
    struct _IO_marker *_next;
    struct _IO_FILE *_sbuf;
    int _pos;
};

typedef struct _IO_FILE FILE;

typedef long __time_t;

typedef uint __useconds_t;

typedef __time_t time_t;

typedef struct ifstream ifstream, *Pifstream;

struct ifstream { // PlaceHolder Structure
};

typedef struct ostream ostream, *Postream;

struct ostream { // PlaceHolder Structure
};

typedef struct istream istream, *Pistream;

struct istream { // PlaceHolder Structure
};

typedef struct allocator allocator, *Pallocator;

struct allocator { // PlaceHolder Structure
};

typedef struct ofstream ofstream, *Pofstream;

struct ofstream { // PlaceHolder Structure
};

typedef undefined _Ios_Openmode;

typedef struct ios ios, *Pios;

struct ios { // PlaceHolder Structure
};


// WARNING! conflicting data type names: /Demangler/std/__cxx11/string - /string

typedef enum Elf_ProgramHeaderType {
    PT_NULL=0,
    PT_LOAD=1,
    PT_DYNAMIC=2,
    PT_INTERP=3,
    PT_NOTE=4,
    PT_SHLIB=5,
    PT_PHDR=6,
    PT_TLS=7,
    PT_GNU_EH_FRAME=1685382480,
    PT_GNU_STACK=1685382481,
    PT_GNU_RELRO=1685382482
} Elf_ProgramHeaderType;

typedef struct Elf64_Rela Elf64_Rela, *PElf64_Rela;

struct Elf64_Rela {
    qword r_offset; // location to apply the relocation action
    qword r_info; // the symbol table index and the type of relocation
    qword r_addend; // a constant addend used to compute the relocatable field value
};

typedef struct Elf64_Shdr Elf64_Shdr, *PElf64_Shdr;

typedef enum Elf_SectionHeaderType {
    SHT_NULL=0,
    SHT_PROGBITS=1,
    SHT_SYMTAB=2,
    SHT_STRTAB=3,
    SHT_RELA=4,
    SHT_HASH=5,
    SHT_DYNAMIC=6,
    SHT_NOTE=7,
    SHT_NOBITS=8,
    SHT_REL=9,
    SHT_SHLIB=10,
    SHT_DYNSYM=11,
    SHT_INIT_ARRAY=14,
    SHT_FINI_ARRAY=15,
    SHT_PREINIT_ARRAY=16,
    SHT_GROUP=17,
    SHT_SYMTAB_SHNDX=18,
    SHT_ANDROID_REL=1610612737,
    SHT_ANDROID_RELA=1610612738,
    SHT_GNU_ATTRIBUTES=1879048181,
    SHT_GNU_HASH=1879048182,
    SHT_GNU_LIBLIST=1879048183,
    SHT_CHECKSUM=1879048184,
    SHT_SUNW_move=1879048186,
    SHT_SUNW_COMDAT=1879048187,
    SHT_SUNW_syminfo=1879048188,
    SHT_GNU_verdef=1879048189,
    SHT_GNU_verneed=1879048190,
    SHT_GNU_versym=1879048191
} Elf_SectionHeaderType;

struct Elf64_Shdr {
    dword sh_name;
    enum Elf_SectionHeaderType sh_type;
    qword sh_flags;
    qword sh_addr;
    qword sh_offset;
    qword sh_size;
    dword sh_link;
    dword sh_info;
    qword sh_addralign;
    qword sh_entsize;
};

typedef struct Elf64_Dyn Elf64_Dyn, *PElf64_Dyn;

typedef enum Elf64_DynTag {
    DT_NULL=0,
    DT_NEEDED=1,
    DT_PLTRELSZ=2,
    DT_PLTGOT=3,
    DT_HASH=4,
    DT_STRTAB=5,
    DT_SYMTAB=6,
    DT_RELA=7,
    DT_RELASZ=8,
    DT_RELAENT=9,
    DT_STRSZ=10,
    DT_SYMENT=11,
    DT_INIT=12,
    DT_FINI=13,
    DT_SONAME=14,
    DT_RPATH=15,
    DT_SYMBOLIC=16,
    DT_REL=17,
    DT_RELSZ=18,
    DT_RELENT=19,
    DT_PLTREL=20,
    DT_DEBUG=21,
    DT_TEXTREL=22,
    DT_JMPREL=23,
    DT_BIND_NOW=24,
    DT_INIT_ARRAY=25,
    DT_FINI_ARRAY=26,
    DT_INIT_ARRAYSZ=27,
    DT_FINI_ARRAYSZ=28,
    DT_RUNPATH=29,
    DT_FLAGS=30,
    DT_PREINIT_ARRAY=32,
    DT_PREINIT_ARRAYSZ=33,
    DT_RELRSZ=35,
    DT_RELR=36,
    DT_RELRENT=37,
    DT_ANDROID_REL=1610612751,
    DT_ANDROID_RELSZ=1610612752,
    DT_ANDROID_RELA=1610612753,
    DT_ANDROID_RELASZ=1610612754,
    DT_ANDROID_RELR=1879040000,
    DT_ANDROID_RELRSZ=1879040001,
    DT_ANDROID_RELRENT=1879040003,
    DT_GNU_PRELINKED=1879047669,
    DT_GNU_CONFLICTSZ=1879047670,
    DT_GNU_LIBLISTSZ=1879047671,
    DT_CHECKSUM=1879047672,
    DT_PLTPADSZ=1879047673,
    DT_MOVEENT=1879047674,
    DT_MOVESZ=1879047675,
    DT_FEATURE_1=1879047676,
    DT_POSFLAG_1=1879047677,
    DT_SYMINSZ=1879047678,
    DT_SYMINENT=1879047679,
    DT_GNU_XHASH=1879047924,
    DT_GNU_HASH=1879047925,
    DT_TLSDESC_PLT=1879047926,
    DT_TLSDESC_GOT=1879047927,
    DT_GNU_CONFLICT=1879047928,
    DT_GNU_LIBLIST=1879047929,
    DT_CONFIG=1879047930,
    DT_DEPAUDIT=1879047931,
    DT_AUDIT=1879047932,
    DT_PLTPAD=1879047933,
    DT_MOVETAB=1879047934,
    DT_SYMINFO=1879047935,
    DT_VERSYM=1879048176,
    DT_RELACOUNT=1879048185,
    DT_RELCOUNT=1879048186,
    DT_FLAGS_1=1879048187,
    DT_VERDEF=1879048188,
    DT_VERDEFNUM=1879048189,
    DT_VERNEED=1879048190,
    DT_VERNEEDNUM=1879048191,
    DT_AUXILIARY=2147483645,
    DT_FILTER=2147483647
} Elf64_DynTag;

struct Elf64_Dyn {
    enum Elf64_DynTag d_tag;
    qword d_val;
};

typedef struct GnuBuildId GnuBuildId, *PGnuBuildId;

struct GnuBuildId {
    dword namesz; // Length of name field
    dword descsz; // Length of description field
    dword type; // Vendor specific type
    char name[4]; // Vendor name
    byte hash[20];
};

typedef struct NoteGnuProperty_4 NoteGnuProperty_4, *PNoteGnuProperty_4;

struct NoteGnuProperty_4 {
    dword namesz; // Length of name field
    dword descsz; // Length of description field
    dword type; // Vendor specific type
    char name[4]; // Vendor name
};

typedef struct Elf64_Ehdr Elf64_Ehdr, *PElf64_Ehdr;

struct Elf64_Ehdr {
    byte e_ident_magic_num;
    char e_ident_magic_str[3];
    byte e_ident_class;
    byte e_ident_data;
    byte e_ident_version;
    byte e_ident_osabi;
    byte e_ident_abiversion;
    byte e_ident_pad[7];
    word e_type;
    word e_machine;
    dword e_version;
    qword e_entry;
    qword e_phoff;
    qword e_shoff;
    dword e_flags;
    word e_ehsize;
    word e_phentsize;
    word e_phnum;
    word e_shentsize;
    word e_shnum;
    word e_shstrndx;
};

typedef struct Elf64_Phdr Elf64_Phdr, *PElf64_Phdr;

struct Elf64_Phdr {
    enum Elf_ProgramHeaderType p_type;
    dword p_flags;
    qword p_offset;
    qword p_vaddr;
    qword p_paddr;
    qword p_filesz;
    qword p_memsz;
    qword p_align;
};

typedef struct NoteAbiTag NoteAbiTag, *PNoteAbiTag;

struct NoteAbiTag {
    dword namesz; // Length of name field
    dword descsz; // Length of description field
    dword type; // Vendor specific type
    char name[4]; // Vendor name
    dword abiType; // 0 == Linux
    dword requiredKernelVersion[3]; // Major.minor.patch
};

typedef struct Elf64_Sym Elf64_Sym, *PElf64_Sym;

struct Elf64_Sym {
    dword st_name;
    byte st_info;
    byte st_other;
    word st_shndx;
    qword st_value;
    qword st_size;
};



undefined FUN_001105fc;
char DAT_001163d0;
undefined *PTR_LOOP_00116008;
undefined1[32] typeinfo;
undefined1[272] cout;
undefined8 stdout;
undefined DAT_001163e0;
undefined DAT_001118ba;
undefined DAT_001118c6;
undefined DAT_001118d2;
undefined DAT_001118de;
undefined DAT_001118ea;
undefined DAT_001118f6;
undefined DAT_00111902;
undefined DAT_0011190e;
undefined DAT_0011191a;
undefined DAT_00111926;
undefined DAT_00111932;
undefined DAT_0011193e;
undefined endl<char,std::char_traits<char>>;
undefined DAT_00111a37;
undefined ~string;
long DAT_00116400;
undefined1 *DAT_00116400;
undefined1 DAT_00116408;
undefined1 DAT_00116409;
undefined1[280] cin;
char DAT_00116408;
char DAT_00116409;

void _DT_INIT(void)

{
  __gmon_start__();
  return;
}



void FUN_00103020(void)

{
  (*(code *)(undefined *)0x0)();
  return;
}



void __cxa_finalize(void)

{
  __cxa_finalize();
  return;
}



void __thiscall std::__cxx11::string::~string(string *this)

{
  ~string(this);
  return;
}



void __thiscall std::__cxx11::string::operator=(string *this,string *param_1)

{
  operator=(this,param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::chrono::_V2::system_clock::now(void)

{
  now();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::append(char *param_1,ulong param_2)

{
  append(param_1,param_2);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

istream * std::getline<>(istream *param_1,string *param_2)

{
  istream *piVar1;
  
  piVar1 = getline<>(param_1,param_2);
  return piVar1;
}



void __thiscall std::ostream::operator<<(ostream *this,ulong param_1)

{
  operator<<(this,param_1);
  return;
}



void __thiscall std::ifstream::~ifstream(ifstream *this)

{
  ~ifstream(this);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__throw_bad_alloc(void)

{
  __throw_bad_alloc();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::get_allocator(void)

{
  get_allocator();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

char * ctime(time_t *__timer)

{
  char *pcVar1;
  
  pcVar1 = ctime(__timer);
  return pcVar1;
}



void __cxa_begin_catch(void)

{
  __cxa_begin_catch();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::c_str(void)

{
  c_str();
  return;
}



void __thiscall std::__cxx11::string::string(string *this,string *param_1)

{
  string(this,param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

size_t strlen(char *__s)

{
  size_t sVar1;
  
  sVar1 = strlen(__s);
  return sVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

int memcmp(void *__s1,void *__s2,size_t __n)

{
  int iVar1;
  
  iVar1 = memcmp(__s1,__s2,__n);
  return iVar1;
}



void __cxa_allocate_exception(void)

{
  __cxa_allocate_exception();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__throw_length_error(char *param_1)

{
  __throw_length_error(param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void * memset(void *__s,int __c,size_t __n)

{
  void *pvVar1;
  
  pvVar1 = memset(__s,__c,__n);
  return pvVar1;
}



void __thiscall std::__cxx11::string::string(string *this,string *param_1)

{
  string(this,param_1);
  return;
}



void __thiscall std::__cxx11::string::operator+=(string *this,char param_1)

{
  operator+=(this,param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::size(void)

{
  size();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

int isupper(int param_1)

{
  int iVar1;
  
  iVar1 = isupper(param_1);
  return iVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::ofstream::is_open(void)

{
  is_open();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__throw_bad_array_new_length(void)

{
  __throw_bad_array_new_length();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void * memcpy(void *__dest,void *__src,size_t __n)

{
  void *pvVar1;
  
  pvVar1 = memcpy(__dest,__src,__n);
  return pvVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

int system(char *__command)

{
  int iVar1;
  
  iVar1 = system(__command);
  return iVar1;
}



void __cxa_atexit(void)

{
  __cxa_atexit();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

ostream * std::operator<<(ostream *param_1,string *param_2)

{
  ostream *poVar1;
  
  poVar1 = operator<<(param_1,param_2);
  return poVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void operator_delete(void *param_1)

{
  operator_delete(param_1);
  return;
}



void __thiscall std::__cxx11::string::operator+=(string *this,char *param_1)

{
  operator+=(this,param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

ostream * std::operator<<(ostream *param_1,char *param_2)

{
  ostream *poVar1;
  
  poVar1 = operator<<(param_1,param_2);
  return poVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void * operator_new(ulong param_1)

{
  void *pvVar1;
  
  pvVar1 = operator_new(param_1);
  return pvVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::substr(ulong param_1,ulong param_2)

{
  substr(param_1,param_2);
  return;
}



void __thiscall std::ostream::operator<<(ostream *this,_func_ostream_ptr_ostream_ptr *param_1)

{
  operator<<(this,param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::operator[](ulong param_1)

{
  operator[](param_1);
  return;
}



void __stack_chk_fail(void)

{
                    // WARNING: Subroutine does not return
  __stack_chk_fail();
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

ostream * std::operator<<(ostream *param_1,char param_2)

{
  ostream *poVar1;
  
  poVar1 = operator<<(param_1,param_2);
  return poVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

int fflush(FILE *__stream)

{
  int iVar1;
  
  iVar1 = fflush(__stream);
  return iVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void exit(int __status)

{
                    // WARNING: Subroutine does not return
  exit(__status);
}



void __thiscall std::__cxx11::string::operator=(string *this,string *param_1)

{
  operator=(this,param_1);
  return;
}



bool __thiscall std::ios::operator_cast_to_bool(ios *this)

{
  bool bVar1;
  
  bVar1 = operator_cast_to_bool(this);
  return bVar1;
}



void __thiscall std::__cxx11::string::operator+=(string *this,string *param_1)

{
  operator+=(this,param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::data(void)

{
  data();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::compare(ulong param_1,ulong param_2,char *param_3)

{
  compare(param_1,param_2,param_3);
  return;
}



void __thiscall std::__cxx11::string::operator=(string *this,char *param_1)

{
  operator=(this,param_1);
  return;
}



void __thiscall std::__cxx11::string::string(string *this,char *param_1,allocator *param_2)

{
  string(this,param_1,param_2);
  return;
}



void __thiscall std::__cxx11::string::string(string *this)

{
  string(this);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

int usleep(__useconds_t __useconds)

{
  int iVar1;
  
  iVar1 = usleep(__useconds);
  return iVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::ofstream::close(void)

{
  close();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

int tolower(int __c)

{
  int iVar1;
  
  iVar1 = tolower(__c);
  return iVar1;
}



void __cxa_rethrow(void)

{
  __cxa_rethrow();
  return;
}



void __thiscall std::ofstream::~ofstream(ofstream *this)

{
  ~ofstream(this);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::length(void)

{
  length();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::reserve(ulong param_1)

{
  reserve(param_1);
  return;
}



void __thiscall std::ifstream::ifstream(void)

{
  ifstream();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void * memmove(void *__dest,void *__src,size_t __n)

{
  void *pvVar1;
  
  pvVar1 = memmove(__dest,__src,__n);
  return pvVar1;
}



void __cxa_end_catch(void)

{
  __cxa_end_catch();
  return;
}



void __cxa_throw(void)

{
                    // WARNING: Subroutine does not return
  __cxa_throw();
}



void __thiscall std::__cxx11::string::string(string *this,allocator *param_1)

{
  string(this,param_1);
  return;
}



void __thiscall std::ostream::operator<<(ostream *this,int param_1)

{
  operator<<(this,param_1);
  return;
}



void _Unwind_Resume(void)

{
                    // WARNING: Subroutine does not return
  _Unwind_Resume();
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

int toupper(int __c)

{
  int iVar1;
  
  iVar1 = toupper(__c);
  return iVar1;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::append(char *param_1)

{
  append(param_1);
  return;
}



void __thiscall std::ofstream::ofstream(void)

{
  ofstream();
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::find(char *param_1,ulong param_2)

{
  find(param_1,param_2);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::operator[](ulong param_1)

{
  operator[](param_1);
  return;
}



// WARNING: Unknown calling convention -- yet parameter storage is locked

void std::__cxx11::string::find(string *param_1,ulong param_2)

{
  find(param_1,param_2);
  return;
}



void processEntry entry(undefined8 param_1,undefined8 param_2)

{
  undefined1 auStack_8 [8];
  
  __libc_start_main(FUN_001105fc,param_2,&stack0x00000008,0,0,param_1,auStack_8);
  do {
                    // WARNING: Do nothing block with infinite loop
  } while( true );
}



// WARNING: Removing unreachable block (ram,0x001038d3)
// WARNING: Removing unreachable block (ram,0x001038df)

void FUN_001038c0(void)

{
  return;
}



// WARNING: Removing unreachable block (ram,0x00103914)
// WARNING: Removing unreachable block (ram,0x00103920)

void FUN_001038f0(void)

{
  return;
}



void _FINI_0(void)

{
  if (DAT_001163d0 != '\0') {
    return;
  }
  __cxa_finalize(PTR_LOOP_00116008);
  FUN_001038c0();
  DAT_001163d0 = 1;
  return;
}



void _INIT_0(void)

{
  FUN_001038f0();
  return;
}



bool FUN_0010397a(char param_1)

{
  int iVar1;
  
  iVar1 = isupper((int)param_1);
  return iVar1 == 0;
}



undefined8 FUN_001039a8(char param_1)

{
  bool bVar1;
  undefined7 extraout_var;
  
  bVar1 = FUN_0010397a(param_1);
  return CONCAT71(extraout_var,(int)CONCAT71(extraout_var,bVar1) == 0);
}



undefined8 FUN_001039cc(char param_1)

{
  bool bVar1;
  undefined7 extraout_var;
  
  bVar1 = FUN_0010397a(param_1);
  return CONCAT71(extraout_var,(int)CONCAT71(extraout_var,bVar1) == 1);
}



string * FUN_001039f0(string *param_1,char param_2)

{
  int iVar1;
  undefined8 uVar2;
  
  std::__cxx11::string::string(param_1);
  uVar2 = FUN_001039a8(param_2);
  if ((char)uVar2 == '\0') {
    std::__cxx11::string::operator+=(param_1,"Black ");
  }
  else {
    std::__cxx11::string::operator+=(param_1,"White ");
  }
  iVar1 = toupper((int)param_2);
  switch(iVar1) {
  case 0x42:
    std::__cxx11::string::operator+=(param_1,"bishop");
    break;
  default:
    std::__cxx11::string::operator+=(param_1,"unknow piece");
    break;
  case 0x4e:
    std::__cxx11::string::operator+=(param_1,"knight");
    break;
  case 0x50:
    std::__cxx11::string::operator+=(param_1,"pawn");
    break;
  case 0x51:
    std::__cxx11::string::operator+=(param_1,"queen");
    break;
  case 0x52:
    std::__cxx11::string::operator+=(param_1,"rook");
  }
  return param_1;
}



void FUN_00103b42(undefined1 *param_1)

{
  long in_FS_OFFSET;
  allocator local_49;
  allocator *local_48;
  allocator *local_40;
  allocator *local_38;
  long local_30;
  
  local_30 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010913c(param_1);
  FUN_0010934a((long *)(param_1 + 0x40));
  FUN_001093b2((undefined8 *)(param_1 + 0x90));
  FUN_001093b2((undefined8 *)(param_1 + 0xa8));
  local_48 = &local_49;
  std::__cxx11::string::string((string *)(param_1 + 0xc0),"pA3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xe0),"pC3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x100),"qa8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x120),"qb8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x140),"qc8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x160),"qf8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x180),"qf8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x1a0),"qh8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x1c0),"qg8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x1e0),"pe3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x200),"rb7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x220),"rh7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x240),"ke8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x260),"qa7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x280),"qg4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x2a0),"ka1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x2c0),"nh5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x2e0),"nb5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x300),"ka2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 800),"qd7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x340),"nf5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x360),"nd5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x380),"na5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x3a0),"ba6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x3c0),"bb6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x3e0),"bd6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x400),"be6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x420),"bf6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x440),"bg6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x460),"qb1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x480),"qa2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x4a0),"qb2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x4c0),"ka1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x4e0),"kh1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x500),"ka8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x520),"kh8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x540),"kc7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x560),"kh4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x580),"kd6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x5a0),"rf7",&local_49);
  FUN_00109ad4();
  local_40 = &local_49;
  std::__cxx11::string::string((string *)(param_1 + 0x5c0),"ke4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x5e0),"pd5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x600),"kc7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x620),"ph6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x640),"pb5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x660),"kc5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x680),"ph3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x6a0),"ka8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x6c0),"kd5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x6e0),"ke7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x700),"ph6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x720),"pe2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x740),"pc5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x760),"ke2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x780),"pb5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x7a0),"kh6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x7c0),"pa6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x7e0),"kc2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x800),"pc3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x820),"kf5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x840),"pg6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x860),"ph3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x880),"kg1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x8a0),"ph6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x8c0),"pf1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x8e0),"kb1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x900),"ph6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x920),"ke4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x940),"pg6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x960),"ke7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x980),"kb8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x9a0),"kf1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x9c0),"pd8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0x9e0),"pg8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xa00),"kh6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xa20),"pc5",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xa40),"kg2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xa60),"kd4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xa80),"ph7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xaa0),"kc8",&local_49);
  FUN_00109ad4();
  local_38 = &local_49;
  std::__cxx11::string::string((string *)(param_1 + 0xac0),"pA2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xae0),"pC2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xb00),"qd7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xb20),"qa7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xb40),"qa7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xb60),"qa7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xb80),"qa7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xba0),"qa1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xbc0),"qg4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xbe0),"pe1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xc00),"rg1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xc20),"rb1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xc40),"ka1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xc60),"qb1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xc80),"qb2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xca0),"ka2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xcc0),"nc1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xce0),"nc2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xd00),"ka1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xd20),"qa2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xd40),"nc3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xd60),"nb3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xd80),"na3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xda0),"bd4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xdc0),"bd3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xde0),"bd2",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xe00),"bd1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xe20),"bc4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xe40),"ba4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xe60),"qa8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xe80),"qh8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xea0),"qh1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xec0),"kh1",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xee0),"ka8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xf00),"kh8",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xf20),"kc7",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xf40),"kh4",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xf60),"kd6",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 0xf80),"kc3",&local_49);
  std::__cxx11::string::string((string *)(param_1 + 4000),"rg7",&local_49);
  FUN_00109ad4();
  *(undefined4 *)(param_1 + 0x102c) = 0;
  param_1[0x1030] = 0;
  param_1[0x1001] = 0;
  param_1[0x1000] = 0;
  param_1[0x1002] = 0;
  param_1[0x1003] = 0;
  param_1[0x1004] = 0;
  param_1[0x1010] = 0;
  memcpy(param_1 + 0xfc0,param_1,0x40);
  param_1[0x1028] = 1;
  param_1[0x1029] = 1;
  param_1[0x102a] = 1;
  param_1[0x102b] = 1;
  if (local_30 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_00104dea(long param_1)

{
  string *psVar1;
  
  FUN_001096ec((long *)(param_1 + 0x90));
  FUN_001096ec((long *)(param_1 + 0xa8));
  FUN_00109716(param_1 + 0x40);
  if (param_1 != -0xac0) {
    psVar1 = (string *)(param_1 + 0xfc0);
    while (psVar1 != (string *)(param_1 + 0xac0)) {
      psVar1 = psVar1 + -0x20;
      std::__cxx11::string::~string(psVar1);
    }
  }
  if (param_1 != -0x5c0) {
    psVar1 = (string *)(param_1 + 0xac0);
    while (psVar1 != (string *)(param_1 + 0x5c0)) {
      psVar1 = psVar1 + -0x20;
      std::__cxx11::string::~string(psVar1);
    }
  }
  if (param_1 != -0xc0) {
    psVar1 = (string *)(param_1 + 0x5c0);
    while (psVar1 != (string *)(param_1 + 0xc0)) {
      psVar1 = psVar1 + -0x20;
      std::__cxx11::string::~string(psVar1);
    }
  }
  FUN_00109692((undefined8 *)(param_1 + 0xa8));
  FUN_00109692((undefined8 *)(param_1 + 0x90));
  FUN_00109584((long *)(param_1 + 0x40));
  return;
}



void FUN_00104f22(long param_1,void *param_2)

{
  memcpy((void *)(param_1 + 0xfc0),param_2,0x40);
  return;
}



void FUN_00104f58(long param_1,undefined8 param_2,undefined8 param_3,char *param_4,char *param_5,
                 char *param_6)

{
  bool bVar1;
  int iVar2;
  undefined7 extraout_var;
  long in_FS_OFFSET;
  int local_30;
  int iStack_2c;
  int local_28;
  int iStack_24;
  char local_14;
  char local_13;
  char local_12;
  undefined1 local_11;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_12 = FUN_001058a0(param_1,param_2);
  local_14 = FUN_001058a0(param_1,param_3);
  if (local_14 == ' ') {
    if (*param_4 == '\x01') {
      local_13 = FUN_0010586a(param_1,*(int *)(param_4 + 4),*(int *)(param_4 + 8));
      bVar1 = FUN_0010397a(local_13);
      if ((int)CONCAT71(extraout_var,bVar1) == 0) {
        FUN_00109772((long *)(param_1 + 0x90),&local_13);
      }
      else {
        FUN_00109772((long *)(param_1 + 0xa8),&local_13);
      }
      *(undefined1 *)
       ((long)*(int *)(param_4 + 8) + param_1 + (long)*(int *)(param_4 + 4) * 8 + 0xfc0) = 0x20;
      *(undefined1 *)(param_1 + 0x1001) = 1;
      memcpy((void *)(param_1 + 0x1004),param_4,0xc);
    }
    else {
      *(undefined1 *)(param_1 + 0x1001) = 0;
      memset((void *)(param_1 + 0x1004),0,0xc);
    }
  }
  else {
    if (*(int *)(param_1 + 0x102c) == 0) {
      FUN_00109772((long *)(param_1 + 0x90),&local_14);
    }
    else {
      FUN_00109772((long *)(param_1 + 0xa8),&local_14);
    }
    *(undefined1 *)(param_1 + 0x1001) = 1;
    memset((void *)(param_1 + 0x1004),0,0xc);
  }
  local_28 = (int)param_2;
  iStack_24 = (int)((ulong)param_2 >> 0x20);
  *(undefined1 *)((long)iStack_24 + param_1 + (long)local_28 * 8 + 0xfc0) = 0x20;
  local_30 = (int)param_3;
  iStack_2c = (int)((ulong)param_3 >> 0x20);
  if (*param_6 == '\x01') {
    *(char *)((long)iStack_2c + param_1 + (long)local_30 * 8 + 0xfc0) = param_6[2];
    memcpy((void *)(param_1 + 0x1024),param_6,3);
  }
  else {
    *(char *)((long)iStack_2c + param_1 + (long)local_30 * 8 + 0xfc0) = local_12;
    memset((void *)(param_1 + 0x1024),0,3);
  }
  if (*param_5 == '\x01') {
    local_11 = FUN_0010586a(param_1,*(int *)(param_5 + 4),*(int *)(param_5 + 8));
    *(undefined1 *)((long)*(int *)(param_5 + 8) + param_1 + (long)*(int *)(param_5 + 4) * 8 + 0xfc0)
         = 0x20;
    *(undefined1 *)
     ((long)*(int *)(param_5 + 0x10) + param_1 + (long)*(int *)(param_5 + 0xc) * 8 + 0xfc0) =
         local_11;
    memcpy((void *)(param_1 + 0x1010),param_5,0x14);
    iVar2 = FUN_00108bb6(param_1);
    *(undefined1 *)(param_1 + 0x1002) = *(undefined1 *)(param_1 + 0x1028 + (long)iVar2);
    iVar2 = FUN_00108bb6(param_1);
    *(undefined1 *)(param_1 + 0x1003) = *(undefined1 *)(param_1 + 0x102a + (long)iVar2);
  }
  else {
    memset((void *)(param_1 + 0x1010),0,0x14);
  }
  iVar2 = toupper((int)local_12);
  if (iVar2 == 0x4b) {
    iVar2 = FUN_00108bb6(param_1);
    *(undefined1 *)(param_1 + 0x1028 + (long)iVar2) = 0;
    iVar2 = FUN_00108bb6(param_1);
    *(undefined1 *)(param_1 + 0x102a + (long)iVar2) = 0;
  }
  else {
    iVar2 = toupper((int)local_12);
    if (iVar2 == 0x52) {
      if (iStack_24 == 0) {
        iVar2 = FUN_00108bb6(param_1);
        *(undefined1 *)(param_1 + 0x102a + (long)iVar2) = 0;
      }
      else if (iStack_24 == 7) {
        iVar2 = FUN_00108bb6(param_1);
        *(undefined1 *)(param_1 + 0x1028 + (long)iVar2) = 0;
      }
    }
  }
  FUN_00108b60(param_1);
  *(undefined1 *)(param_1 + 0x1000) = 1;
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_001053c2(long param_1)

{
  undefined1 uVar1;
  int iVar2;
  undefined1 *puVar3;
  long in_FS_OFFSET;
  undefined1 local_7b;
  int local_78;
  int local_74;
  int local_70;
  int local_6c;
  string local_68 [32];
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_00108ef2(local_68,param_1);
  std::__cxx11::string::string(local_48,local_68);
  FUN_00108c08(param_1,(ulong)local_48,&local_78,&local_70,(undefined1 *)0x0);
  std::__cxx11::string::~string(local_48);
  uVar1 = FUN_0010586a(param_1,local_70,local_6c);
  if (*(char *)(param_1 + 0x1024) == '\x01') {
    *(undefined1 *)((long)local_74 + param_1 + (long)local_78 * 8 + 0xfc0) =
         *(undefined1 *)(param_1 + 0x1025);
  }
  else {
    *(undefined1 *)((long)local_74 + param_1 + (long)local_78 * 8 + 0xfc0) = uVar1;
  }
  FUN_00108b60(param_1);
  if (*(char *)(param_1 + 0x1001) == '\0') {
    *(undefined1 *)((long)local_6c + param_1 + (long)local_70 * 8 + 0xfc0) = 0x20;
  }
  else {
    if (*(int *)(param_1 + 0x102c) == 0) {
      puVar3 = (undefined1 *)FUN_0010983e(param_1 + 0xa8);
      local_7b = *puVar3;
      FUN_001098a4(param_1 + 0xa8);
    }
    else {
      puVar3 = (undefined1 *)FUN_0010983e(param_1 + 0x90);
      local_7b = *puVar3;
      FUN_001098a4(param_1 + 0x90);
    }
    if (*(char *)(param_1 + 0x1004) == '\0') {
      *(undefined1 *)((long)local_6c + param_1 + (long)local_70 * 8 + 0xfc0) = local_7b;
    }
    else {
      *(undefined1 *)
       ((long)*(int *)(param_1 + 0x100c) + param_1 + (long)*(int *)(param_1 + 0x1008) * 8 + 0xfc0) =
           local_7b;
      *(undefined1 *)((long)local_6c + param_1 + (long)local_70 * 8 + 0xfc0) = 0x20;
    }
  }
  if (*(char *)(param_1 + 0x1010) != '\0') {
    uVar1 = FUN_0010586a(param_1,*(int *)(param_1 + 0x101c),*(int *)(param_1 + 0x1020));
    *(undefined1 *)
     ((long)*(int *)(param_1 + 0x1020) + param_1 + (long)*(int *)(param_1 + 0x101c) * 8 + 0xfc0) =
         0x20;
    *(undefined1 *)
     ((long)*(int *)(param_1 + 0x1018) + param_1 + (long)*(int *)(param_1 + 0x1014) * 8 + 0xfc0) =
         uVar1;
    iVar2 = FUN_00108bb6(param_1);
    *(undefined1 *)(param_1 + 0x1028 + (long)iVar2) = *(undefined1 *)(param_1 + 0x1002);
    iVar2 = FUN_00108bb6(param_1);
    *(undefined1 *)(param_1 + 0x102a + (long)iVar2) = *(undefined1 *)(param_1 + 0x1003);
  }
  *(undefined1 *)(param_1 + 0x1000) = 0;
  *(undefined1 *)(param_1 + 0x1001) = 0;
  *(undefined1 *)(param_1 + 0x1004) = 0;
  *(undefined1 *)(param_1 + 0x1010) = 0;
  *(undefined1 *)(param_1 + 0x1024) = 0;
  *(undefined1 *)(param_1 + 0x1030) = 0;
  FUN_00108fc8(param_1);
  std::__cxx11::string::~string(local_68);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined1 FUN_00105812(long param_1)

{
  return *(undefined1 *)(param_1 + 0x1000);
}



undefined1 FUN_0010582c(long param_1,int param_2,int param_3)

{
  undefined1 uVar1;
  
  if (param_2 == 2) {
    uVar1 = *(undefined1 *)(param_1 + 0x102a + (long)param_3);
  }
  else {
    uVar1 = *(undefined1 *)(param_1 + 0x1028 + (long)param_3);
  }
  return uVar1;
}



undefined1 FUN_0010586a(long param_1,int param_2,int param_3)

{
  return *(undefined1 *)((long)param_3 + param_1 + (long)param_2 * 8 + 0xfc0);
}



undefined1 FUN_001058a0(long param_1,undefined8 param_2)

{
  undefined4 local_18;
  undefined4 uStack_14;
  
  local_18 = (int)param_2;
  uStack_14 = (int)((ulong)param_2 >> 0x20);
  return *(undefined1 *)((long)uStack_14 + param_1 + (long)local_18 * 8 + 0xfc0);
}



undefined1 FUN_001058d4(long param_1,int param_2,int param_3,undefined1 *param_4)

{
  undefined1 local_9;
  
  if (param_4 == (undefined1 *)0x0) {
    local_9 = FUN_0010586a(param_1,param_2,param_3);
  }
  else if ((param_2 == *(int *)(param_4 + 4)) && (param_3 == *(int *)(param_4 + 8))) {
    local_9 = 0x20;
  }
  else if ((param_2 == *(int *)(param_4 + 0xc)) && (param_3 == *(int *)(param_4 + 0x10))) {
    local_9 = *param_4;
  }
  else {
    local_9 = FUN_0010586a(param_1,param_2,param_3);
  }
  return local_9;
}



undefined8 FUN_0010596e(long param_1,int param_2,int param_3,int param_4)

{
  char cVar1;
  bool bVar2;
  int iVar3;
  int iVar4;
  undefined7 extraout_var;
  undefined7 extraout_var_00;
  undefined7 extraout_var_01;
  undefined7 extraout_var_02;
  undefined7 extraout_var_03;
  undefined7 extraout_var_04;
  undefined7 extraout_var_05;
  undefined7 extraout_var_06;
  undefined7 extraout_var_07;
  undefined8 uVar5;
  long in_FS_OFFSET;
  int local_a4;
  int local_a0;
  int local_9c;
  int local_98;
  int local_94;
  int local_90;
  int local_8c;
  int local_88;
  int local_84;
  int local_80;
  int local_7c;
  int local_78;
  int local_74;
  int local_58 [18];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_a4 = param_3;
  do {
    local_a4 = local_a4 + 1;
    local_a0 = param_3;
    if (7 < local_a4) goto LAB_00105b3d;
    cVar1 = FUN_001058d4(param_1,param_2,local_a4,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_4 == (int)CONCAT71(extraout_var,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && (local_a4 == param_3 + 1)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_00105b3d:
  do {
    local_a0 = local_a0 + -1;
    local_9c = param_2;
    if (local_a0 < 0) goto LAB_00105c11;
    cVar1 = FUN_001058d4(param_1,param_2,local_a0,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_4 == (int)CONCAT71(extraout_var_00,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && (local_a0 == param_3 + -1)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_00105c11:
  do {
    local_9c = local_9c + 1;
    local_98 = param_2;
    if (7 < local_9c) goto LAB_00105ce5;
    cVar1 = FUN_001058d4(param_1,local_9c,param_3,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_4 == (int)CONCAT71(extraout_var_01,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && (local_9c == param_2 + 1)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_00105ce5:
  do {
    local_98 = local_98 + -1;
    local_94 = param_2;
    local_90 = param_3;
    if (local_98 < 0) goto LAB_00105e2e;
    cVar1 = FUN_001058d4(param_1,local_98,param_3,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_4 == (int)CONCAT71(extraout_var_02,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && (local_98 == param_2 + -1)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_00105e2e:
  do {
    local_90 = local_90 + 1;
    local_94 = local_94 + 1;
    local_8c = param_2;
    local_88 = param_3;
    if ((7 < local_94) || (7 < local_90)) goto LAB_00105f71;
    cVar1 = FUN_001058d4(param_1,local_94,local_90,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_03,bVar2);
  if (param_4 == iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_94 == param_2 + 1)) && (local_90 == param_3 + 1)) &&
       (iVar3 == 1)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && ((local_94 == param_2 + 1 && (local_90 == param_3 + 1)))) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_00105f71:
  do {
    local_88 = local_88 + -1;
    local_8c = local_8c + 1;
    local_84 = param_2;
    local_80 = param_3;
    if ((7 < local_8c) || (local_88 < 0)) goto LAB_001060a2;
    cVar1 = FUN_001058d4(param_1,local_8c,local_88,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_04,bVar2);
  if (param_4 == iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_8c == param_2 + 1)) && (local_88 == param_3 + -1)) &&
       (iVar3 == 1)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && ((local_8c == param_2 + 1 && (local_88 == param_3 + -1)))) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_001060a2:
  do {
    local_80 = local_80 + 1;
    local_84 = local_84 + -1;
    local_7c = param_2;
    local_78 = param_3;
    if ((local_84 < 0) || (7 < local_80)) goto LAB_001061d0;
    cVar1 = FUN_001058d4(param_1,local_84,local_80,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_05,bVar2);
  if (param_4 == iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_84 == param_2 + -1)) && (local_80 == param_3 + 1)) &&
       (iVar3 == 0)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && ((local_84 == param_2 + -1 && (local_80 == param_3 + 1)))) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_001061d0:
  do {
    local_78 = local_78 + -1;
    local_7c = local_7c + -1;
    if ((local_7c < 0) || (local_78 < 0)) goto LAB_001061e3;
    cVar1 = FUN_001058d4(param_1,local_7c,local_78,(undefined1 *)0x0);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_06,bVar2);
  if (param_4 == iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_7c == param_2 + -1)) && (local_78 == param_3 + -1)) &&
       (iVar3 == 0)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
      uVar5 = 1;
      goto LAB_00106317;
    }
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x4b) && ((local_7c == param_2 + -1 && (local_78 == param_3 + -1)))) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
LAB_001061e3:
  local_58[0] = 1;
  local_58[1] = 0xfffffffe;
  local_58[2] = 2;
  local_58[3] = 0xffffffff;
  local_58[4] = 2;
  local_58[5] = 1;
  local_58[6] = 1;
  local_58[7] = 2;
  local_58[8] = 0xffffffff;
  local_58[9] = 0xfffffffe;
  local_58[10] = 0xfffffffe;
  local_58[0xb] = 0xffffffff;
  local_58[0xc] = 0xfffffffe;
  local_58[0xd] = 1;
  local_58[0xe] = 0xffffffff;
  local_58[0xf] = 2;
  for (local_74 = 0; local_74 < 8; local_74 = local_74 + 1) {
    iVar3 = param_2 + local_58[(long)local_74 * 2];
    iVar4 = param_3 + local_58[(long)local_74 * 2 + 1];
    if (((((-1 < iVar3) && (iVar3 < 8)) && (-1 < iVar4)) &&
        ((iVar4 < 8 && (cVar1 = FUN_001058d4(param_1,iVar3,iVar4,(undefined1 *)0x0), cVar1 != ' ')))
        ) && ((bVar2 = FUN_0010397a(cVar1), param_4 == (int)CONCAT71(extraout_var_07,bVar2) &&
              (iVar3 = toupper((int)cVar1), iVar3 == 0x4e)))) {
      uVar5 = 1;
      goto LAB_00106317;
    }
  }
  uVar5 = 0;
LAB_00106317:
  if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
    return uVar5;
  }
                    // WARNING: Subroutine does not return
  __stack_chk_fail();
}



undefined8 *
FUN_0010632e(undefined8 *param_1,long param_2,int param_3,int param_4,int param_5,
            undefined1 *param_6)

{
  char cVar1;
  bool bVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  undefined7 extraout_var;
  undefined7 extraout_var_00;
  undefined7 extraout_var_01;
  undefined7 extraout_var_02;
  undefined7 extraout_var_03;
  undefined7 extraout_var_04;
  undefined7 extraout_var_05;
  undefined7 extraout_var_06;
  undefined7 extraout_var_07;
  ulong uVar6;
  undefined8 *puVar7;
  long in_FS_OFFSET;
  int local_a4;
  int local_a0;
  int local_9c;
  int local_98;
  int local_94;
  int local_90;
  int local_8c;
  int local_88;
  int local_84;
  int local_80;
  int local_7c;
  int local_78;
  int local_74;
  int local_58 [18];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  *param_1 = 0;
  param_1[0x12] = 0;
  puVar7 = (undefined8 *)((ulong)(param_1 + 1) & 0xfffffffffffffff8);
  for (uVar6 = (ulong)(((int)param_1 -
                       (int)(undefined8 *)((ulong)(param_1 + 1) & 0xfffffffffffffff8)) + 0x98U >> 3)
      ; local_a4 = param_4, uVar6 != 0; uVar6 = uVar6 - 1) {
    *puVar7 = 0;
    puVar7 = puVar7 + 1;
  }
  do {
    local_a4 = local_a4 + 1;
    local_a0 = param_4;
    if (7 < local_a4) goto LAB_00106631;
    cVar1 = FUN_001058d4(param_2,param_3,local_a4,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_5 != (int)CONCAT71(extraout_var,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,param_3,local_a4,0,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x4b) && (local_a4 == param_4 + 1)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,param_3,local_a4,0,(char)iVar3);
      }
    }
  }
LAB_00106631:
  do {
    local_a0 = local_a0 + -1;
    local_9c = param_3;
    if (local_a0 < 0) goto LAB_00106777;
    cVar1 = FUN_001058d4(param_2,param_3,local_a0,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_5 != (int)CONCAT71(extraout_var_00,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,param_3,local_a0,0,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x4b) && (local_a0 == param_4 + -1)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,param_3,local_a0,0,(char)iVar3);
      }
    }
  }
LAB_00106777:
  do {
    local_9c = local_9c + 1;
    local_98 = param_3;
    if (7 < local_9c) goto LAB_001068bd;
    cVar1 = FUN_001058d4(param_2,local_9c,param_4,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_5 != (int)CONCAT71(extraout_var_01,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,local_9c,param_4,1,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x4b) && (local_9c == param_3 + 1)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,local_9c,param_4,1,(char)iVar3);
      }
    }
  }
LAB_001068bd:
  do {
    local_98 = local_98 + -1;
    local_94 = param_3;
    local_90 = param_4;
    if (local_98 < 0) goto LAB_00106aae;
    cVar1 = FUN_001058d4(param_2,local_98,param_4,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_5 != (int)CONCAT71(extraout_var_02,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,local_98,param_4,1,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x4b) && (local_98 == param_3 + -1)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,local_98,param_4,1,(char)iVar3);
      }
    }
  }
LAB_00106aae:
  do {
    local_90 = local_90 + 1;
    local_94 = local_94 + 1;
    local_8c = param_3;
    local_88 = param_4;
    if ((7 < local_94) || (7 < local_90)) goto LAB_00106c8c;
    cVar1 = FUN_001058d4(param_2,local_94,local_90,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_03,bVar2);
  if (param_5 != iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_94 == param_3 + 1)) && (local_90 == param_4 + 1)) &&
       (iVar3 == 1)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,local_94,local_90,2,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,local_94,local_90,2,(char)iVar3);
      }
      else {
        iVar3 = toupper((int)cVar1);
        if ((iVar3 == 0x4b) && ((local_94 == param_3 + 1 && (local_90 == param_4 + 1)))) {
          iVar3 = toupper((int)cVar1);
          FUN_00108a92(param_2,(undefined1 *)param_1,local_94,local_90,2,(char)iVar3);
        }
      }
    }
  }
LAB_00106c8c:
  do {
    local_88 = local_88 + -1;
    local_8c = local_8c + 1;
    local_84 = param_3;
    local_80 = param_4;
    if ((7 < local_8c) || (local_88 < 0)) goto LAB_00106e4f;
    cVar1 = FUN_001058d4(param_2,local_8c,local_88,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_04,bVar2);
  if (param_5 != iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_8c == param_3 + 1)) && (local_88 == param_4 + -1)) &&
       (iVar3 == 1)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,local_8c,local_88,2,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,local_8c,local_88,2,(char)iVar3);
      }
      else {
        iVar3 = toupper((int)cVar1);
        if ((iVar3 == 0x4b) && ((local_8c == param_3 + 1 && (local_88 == param_4 + -1)))) {
          iVar3 = toupper((int)cVar1);
          FUN_00108a92(param_2,(undefined1 *)param_1,local_8c,local_88,2,(char)iVar3);
        }
      }
    }
  }
LAB_00106e4f:
  do {
    local_80 = local_80 + 1;
    local_84 = local_84 + -1;
    local_7c = param_3;
    local_78 = param_4;
    if ((local_84 < 0) || (7 < local_80)) goto LAB_0010700f;
    cVar1 = FUN_001058d4(param_2,local_84,local_80,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_05,bVar2);
  if (param_5 != iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_84 == param_3 + -1)) && (local_80 == param_4 + 1)) &&
       (iVar3 == 0)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,local_84,local_80,2,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,local_84,local_80,2,(char)iVar3);
      }
      else {
        iVar3 = toupper((int)cVar1);
        if ((iVar3 == 0x4b) && ((local_84 == param_3 + -1 && (local_80 == param_4 + 1)))) {
          iVar3 = toupper((int)cVar1);
          FUN_00108a92(param_2,(undefined1 *)param_1,local_84,local_80,2,(char)iVar3);
        }
      }
    }
  }
LAB_0010700f:
  do {
    local_78 = local_78 + -1;
    local_7c = local_7c + -1;
    if ((local_7c < 0) || (local_78 < 0)) goto LAB_00107022;
    cVar1 = FUN_001058d4(param_2,local_7c,local_78,param_6);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  iVar3 = (int)CONCAT71(extraout_var_06,bVar2);
  if (param_5 != iVar3) {
    iVar4 = toupper((int)cVar1);
    if ((((iVar4 == 0x50) && (local_7c == param_3 + -1)) && (local_78 == param_4 + -1)) &&
       (iVar3 == 0)) {
      iVar3 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,local_7c,local_78,2,(char)iVar3);
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x42)) {
        iVar3 = toupper((int)cVar1);
        FUN_00108a92(param_2,(undefined1 *)param_1,local_7c,local_78,2,(char)iVar3);
      }
      else {
        iVar3 = toupper((int)cVar1);
        if ((iVar3 == 0x4b) && ((local_7c == param_3 + -1 && (local_78 == param_4 + -1)))) {
          iVar3 = toupper((int)cVar1);
          FUN_00108a92(param_2,(undefined1 *)param_1,local_7c,local_78,2,(char)iVar3);
        }
      }
    }
  }
LAB_00107022:
  local_58[0] = 1;
  local_58[1] = 0xfffffffe;
  local_58[2] = 2;
  local_58[3] = 0xffffffff;
  local_58[4] = 2;
  local_58[5] = 1;
  local_58[6] = 1;
  local_58[7] = 2;
  local_58[8] = 0xffffffff;
  local_58[9] = 0xfffffffe;
  local_58[10] = 0xfffffffe;
  local_58[0xb] = 0xffffffff;
  local_58[0xc] = 0xfffffffe;
  local_58[0xd] = 1;
  local_58[0xe] = 0xffffffff;
  local_58[0xf] = 2;
  local_74 = 0;
  do {
    if (7 < local_74) {
code_r0x00107195:
      if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
        return param_1;
      }
                    // WARNING: Subroutine does not return
      __stack_chk_fail();
    }
    iVar3 = param_3 + local_58[(long)local_74 * 2];
    iVar4 = param_4 + local_58[(long)local_74 * 2 + 1];
    if (((((-1 < iVar3) && (iVar3 < 8)) && (-1 < iVar4)) &&
        ((iVar4 < 8 && (cVar1 = FUN_001058d4(param_2,iVar3,iVar4,param_6), cVar1 != ' ')))) &&
       ((bVar2 = FUN_0010397a(cVar1), param_5 != (int)CONCAT71(extraout_var_07,bVar2) &&
        (iVar5 = toupper((int)cVar1), iVar5 == 0x4e)))) {
      iVar5 = toupper((int)cVar1);
      FUN_00108a92(param_2,(undefined1 *)param_1,iVar3,iVar4,3,(char)iVar5);
      goto code_r0x00107195;
    }
    local_74 = local_74 + 1;
  } while( true );
}



undefined1 FUN_001071b2(long param_1,int param_2,int param_3,int param_4)

{
  char cVar1;
  bool bVar2;
  int iVar3;
  int iVar4;
  undefined7 extraout_var;
  undefined7 extraout_var_00;
  undefined7 extraout_var_01;
  undefined7 extraout_var_02;
  undefined7 extraout_var_03;
  undefined7 extraout_var_04;
  undefined7 extraout_var_05;
  undefined7 extraout_var_06;
  undefined7 extraout_var_07;
  undefined7 extraout_var_08;
  undefined7 extraout_var_09;
  long in_FS_OFFSET;
  undefined1 local_9e;
  int local_94;
  int local_90;
  int local_8c;
  int local_88;
  int local_84;
  int local_80;
  int local_7c;
  int local_78;
  int local_74;
  int local_70;
  int local_6c;
  int local_68;
  int local_64;
  int local_58 [18];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_9e = 0;
  local_94 = param_3;
  do {
    local_94 = local_94 + 1;
    local_90 = param_3;
    if (7 < local_94) goto LAB_0010731e;
    cVar1 = FUN_0010586a(param_1,param_2,local_94);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if ((param_4 != (int)CONCAT71(extraout_var,bVar2)) &&
     ((iVar3 = toupper((int)cVar1), iVar3 == 0x51 || (iVar3 = toupper((int)cVar1), iVar3 == 0x52))))
  {
    local_9e = 1;
  }
LAB_0010731e:
  do {
    local_90 = local_90 + -1;
    local_8c = param_2;
    if (local_90 < 0) goto LAB_00107418;
    cVar1 = FUN_0010586a(param_1,param_2,local_90);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if ((param_4 != (int)CONCAT71(extraout_var_00,bVar2)) &&
     ((iVar3 = toupper((int)cVar1), iVar3 == 0x51 || (iVar3 = toupper((int)cVar1), iVar3 == 0x52))))
  {
    local_9e = 1;
  }
LAB_00107418:
  do {
    local_8c = local_8c + 1;
    local_88 = param_2;
    if (7 < local_8c) goto LAB_00107505;
    cVar1 = FUN_0010586a(param_1,local_8c,param_3);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_4 != (int)CONCAT71(extraout_var_01,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if (((iVar3 == 0x50) && (bVar2 = FUN_0010397a(cVar1), (int)CONCAT71(extraout_var_02,bVar2) == 1)
        ) && (local_8c == param_2 + 1)) {
      bVar2 = true;
    }
    else {
      bVar2 = false;
    }
    if (bVar2) {
      local_9e = 1;
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
        local_9e = 1;
      }
    }
  }
LAB_00107505:
  do {
    local_88 = local_88 + -1;
    local_84 = param_2;
    local_80 = param_3;
    if (local_88 < 0) goto LAB_001075a5;
    cVar1 = FUN_0010586a(param_1,local_88,param_3);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if (param_4 != (int)CONCAT71(extraout_var_03,bVar2)) {
    iVar3 = toupper((int)cVar1);
    if (((iVar3 == 0x50) && (bVar2 = FUN_0010397a(cVar1), (int)CONCAT71(extraout_var_04,bVar2) == 0)
        ) && (local_88 == param_2 + -1)) {
      bVar2 = true;
    }
    else {
      bVar2 = false;
    }
    if (bVar2) {
      local_9e = 1;
    }
    else {
      iVar3 = toupper((int)cVar1);
      if ((iVar3 == 0x51) || (iVar3 = toupper((int)cVar1), iVar3 == 0x52)) {
        local_9e = 1;
      }
    }
  }
LAB_001075a5:
  do {
    local_80 = local_80 + 1;
    local_84 = local_84 + 1;
    local_7c = param_2;
    local_78 = param_3;
    if ((7 < local_84) || (7 < local_80)) goto LAB_0010764b;
    cVar1 = FUN_0010586a(param_1,local_84,local_80);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if ((param_4 != (int)CONCAT71(extraout_var_05,bVar2)) &&
     ((iVar3 = toupper((int)cVar1), iVar3 == 0x51 || (iVar3 = toupper((int)cVar1), iVar3 == 0x42))))
  {
    local_9e = 1;
  }
LAB_0010764b:
  do {
    local_78 = local_78 + -1;
    local_7c = local_7c + 1;
    local_74 = param_2;
    local_70 = param_3;
    if ((7 < local_7c) || (local_78 < 0)) goto LAB_001076f1;
    cVar1 = FUN_0010586a(param_1,local_7c,local_78);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if ((param_4 != (int)CONCAT71(extraout_var_06,bVar2)) &&
     ((iVar3 = toupper((int)cVar1), iVar3 == 0x51 || (iVar3 = toupper((int)cVar1), iVar3 == 0x42))))
  {
    local_9e = 1;
  }
LAB_001076f1:
  do {
    local_70 = local_70 + 1;
    local_74 = local_74 + -1;
    local_6c = param_2;
    local_68 = param_3;
    if ((local_74 < 0) || (7 < local_70)) goto LAB_00107797;
    cVar1 = FUN_0010586a(param_1,local_74,local_70);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if ((param_4 != (int)CONCAT71(extraout_var_07,bVar2)) &&
     ((iVar3 = toupper((int)cVar1), iVar3 == 0x51 || (iVar3 = toupper((int)cVar1), iVar3 == 0x42))))
  {
    local_9e = 1;
  }
LAB_00107797:
  do {
    local_68 = local_68 + -1;
    local_6c = local_6c + -1;
    if ((local_6c < 0) || (local_68 < 0)) goto LAB_001077aa;
    cVar1 = FUN_0010586a(param_1,local_6c,local_68);
  } while (cVar1 == ' ');
  bVar2 = FUN_0010397a(cVar1);
  if ((param_4 != (int)CONCAT71(extraout_var_08,bVar2)) &&
     ((iVar3 = toupper((int)cVar1), iVar3 == 0x51 || (iVar3 = toupper((int)cVar1), iVar3 == 0x42))))
  {
    local_9e = 1;
  }
LAB_001077aa:
  local_58[0] = 1;
  local_58[1] = 0xfffffffe;
  local_58[2] = 2;
  local_58[3] = 0xffffffff;
  local_58[4] = 2;
  local_58[5] = 1;
  local_58[6] = 1;
  local_58[7] = 2;
  local_58[8] = 0xffffffff;
  local_58[9] = 0xfffffffe;
  local_58[10] = 0xfffffffe;
  local_58[0xb] = 0xffffffff;
  local_58[0xc] = 0xfffffffe;
  local_58[0xd] = 1;
  local_58[0xe] = 0xffffffff;
  local_58[0xf] = 2;
  local_64 = 0;
  do {
    if (7 < local_64) {
LAB_001078d8:
      if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
        return local_9e;
      }
                    // WARNING: Subroutine does not return
      __stack_chk_fail();
    }
    iVar3 = param_2 + local_58[(long)local_64 * 2];
    iVar4 = param_3 + local_58[(long)local_64 * 2 + 1];
    if (((((-1 < iVar3) && (iVar3 < 8)) && (-1 < iVar4)) &&
        ((iVar4 < 8 && (cVar1 = FUN_0010586a(param_1,iVar3,iVar4), cVar1 != ' ')))) &&
       ((bVar2 = FUN_0010397a(cVar1), param_4 != (int)CONCAT71(extraout_var_09,bVar2) &&
        (iVar3 = toupper((int)cVar1), iVar3 == 0x4e)))) {
      local_9e = 1;
      goto LAB_001078d8;
    }
    local_64 = local_64 + 1;
  } while( true );
}



bool FUN_001078f6(long param_1,int param_2,int param_3)

{
  char cVar1;
  
  cVar1 = FUN_0010586a(param_1,param_2,param_3);
  return cVar1 != ' ';
}



undefined1 FUN_00107938(long param_1,undefined8 param_2,undefined8 param_3,int param_4)

{
  bool bVar1;
  int iVar2;
  undefined8 *puVar3;
  int iVar4;
  int local_50;
  int iStack_4c;
  int local_48;
  int iStack_44;
  undefined1 local_29;
  int local_28;
  int local_24;
  int local_20;
  int local_1c;
  int local_18;
  int local_14;
  int local_10;
  int local_c;
  
  local_29 = 0;
  local_48 = (int)param_2;
  local_50 = (int)param_3;
  iStack_4c = (int)((ulong)param_3 >> 0x20);
  iStack_44 = (int)((ulong)param_2 >> 0x20);
  if (param_4 == 2) {
    if ((local_48 < local_50) && (iStack_44 < iStack_4c)) {
      local_29 = 1;
      local_18 = 1;
      while( true ) {
        iVar4 = -(local_50 - local_48);
        iVar2 = local_50 - local_48;
        if (-1 < iVar4) {
          iVar2 = iVar4;
        }
        if (iVar2 <= local_18) break;
        bVar1 = FUN_001078f6(param_1,local_48 + local_18,iStack_44 + local_18);
        if (bVar1) {
          local_29 = 0;
          std::operator<<((ostream *)std::cout,"Diagonal path up-right is not clear!\n");
        }
        local_18 = local_18 + 1;
      }
    }
    else if ((local_48 < local_50) && (iStack_4c < iStack_44)) {
      local_29 = 1;
      local_14 = 1;
      while( true ) {
        iVar4 = -(local_50 - local_48);
        iVar2 = local_50 - local_48;
        if (-1 < iVar4) {
          iVar2 = iVar4;
        }
        if (iVar2 <= local_14) break;
        bVar1 = FUN_001078f6(param_1,local_48 + local_14,iStack_44 - local_14);
        if (bVar1) {
          local_29 = 0;
          std::operator<<((ostream *)std::cout,"Diagonal path up-left is not clear!\n");
        }
        local_14 = local_14 + 1;
      }
    }
    else if ((local_50 < local_48) && (iStack_44 < iStack_4c)) {
      local_29 = 1;
      local_10 = 1;
      while( true ) {
        iVar4 = -(local_50 - local_48);
        iVar2 = local_50 - local_48;
        if (-1 < iVar4) {
          iVar2 = iVar4;
        }
        if (iVar2 <= local_10) break;
        bVar1 = FUN_001078f6(param_1,local_48 - local_10,iStack_44 + local_10);
        if (bVar1) {
          local_29 = 0;
          std::operator<<((ostream *)std::cout,"Diagonal path down-right is not clear!\n");
        }
        local_10 = local_10 + 1;
      }
    }
    else {
      if ((local_48 <= local_50) || (iStack_44 <= iStack_4c)) {
        puVar3 = (undefined8 *)__cxa_allocate_exception(8);
        *puVar3 = "Error. Diagonal move not allowed";
                    // WARNING: Subroutine does not return
        __cxa_throw(puVar3,char_const*::typeinfo,0);
      }
      local_29 = 1;
      local_c = 1;
      while( true ) {
        iVar4 = -(local_50 - local_48);
        iVar2 = local_50 - local_48;
        if (-1 < iVar4) {
          iVar2 = iVar4;
        }
        if (iVar2 <= local_c) break;
        bVar1 = FUN_001078f6(param_1,local_48 - local_c,iStack_44 - local_c);
        if (bVar1) {
          local_29 = 0;
          std::operator<<((ostream *)std::cout,"Diagonal path down-left is not clear!\n");
        }
        local_c = local_c + 1;
      }
    }
  }
  else if (param_4 < 3) {
    if (param_4 == 0) {
      if (iStack_44 == iStack_4c) {
        std::operator<<((ostream *)std::cout,
                        "Error. Movement is horizontal but column is the same\n");
      }
      else if (iStack_44 < iStack_4c) {
        local_29 = 1;
        while (local_28 = iStack_44 + 1, local_28 < iStack_4c) {
          bVar1 = FUN_001078f6(param_1,local_48,local_28);
          iStack_44 = local_28;
          if (bVar1) {
            local_29 = 0;
            std::operator<<((ostream *)std::cout,"Horizontal path to the right is not clear!\n");
          }
        }
      }
      else {
        local_29 = 1;
        while (local_24 = iStack_44 + -1, iStack_4c < local_24) {
          bVar1 = FUN_001078f6(param_1,local_48,local_24);
          iStack_44 = local_24;
          if (bVar1) {
            local_29 = 0;
            std::operator<<((ostream *)std::cout,"Horizontal path to the left is not clear!\n");
          }
        }
      }
    }
    else if (param_4 == 1) {
      if (local_48 == local_50) {
        std::operator<<((ostream *)std::cout,"Error. Movement is vertical but row is the same\n");
        puVar3 = (undefined8 *)__cxa_allocate_exception(8);
        *puVar3 = "Error. Movement is vertical but row is the same";
                    // WARNING: Subroutine does not return
        __cxa_throw(puVar3,char_const*::typeinfo,0);
      }
      if (local_48 < local_50) {
        local_29 = 1;
        while (local_20 = local_48 + 1, local_20 < local_50) {
          bVar1 = FUN_001078f6(param_1,local_20,iStack_44);
          local_48 = local_20;
          if (bVar1) {
            local_29 = 0;
            std::operator<<((ostream *)std::cout,"Vertical path up is not clear!\n");
          }
        }
      }
      else {
        local_29 = 1;
        while (local_1c = local_48 + -1, local_50 < local_1c) {
          bVar1 = FUN_001078f6(param_1,local_1c,iStack_44);
          local_48 = local_1c;
          if (bVar1) {
            local_29 = 0;
            std::operator<<((ostream *)std::cout,"Vertical path down is not clear!\n");
          }
        }
      }
    }
  }
  return local_29;
}



undefined1 FUN_00107d82(long param_1,undefined8 param_2,undefined8 param_3,int param_4)

{
  bool bVar1;
  char cVar2;
  int iVar3;
  undefined7 extraout_var;
  undefined7 extraout_var_00;
  undefined8 *puVar4;
  undefined7 extraout_var_01;
  undefined7 extraout_var_02;
  undefined7 extraout_var_03;
  undefined7 extraout_var_04;
  undefined7 extraout_var_05;
  undefined7 extraout_var_06;
  long lVar5;
  int iVar6;
  long in_FS_OFFSET;
  int local_f0;
  int iStack_ec;
  int local_e8;
  int iStack_e4;
  undefined1 local_c9;
  int local_c8;
  int local_c4;
  int local_c0;
  int local_bc;
  int local_b8;
  int local_b4;
  int local_b0;
  int local_ac;
  undefined8 local_a8 [19];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_c9 = 0;
  puVar4 = local_a8;
  for (lVar5 = 0x13; lVar5 != 0; lVar5 = lVar5 + -1) {
    *puVar4 = 0;
    puVar4 = puVar4 + 1;
  }
  local_e8 = (int)param_2;
  local_f0 = (int)param_3;
  iStack_ec = (int)((ulong)param_3 >> 0x20);
  iStack_e4 = (int)((ulong)param_2 >> 0x20);
  if (param_4 == 2) {
    if ((local_e8 < local_f0) && (iStack_e4 < iStack_ec)) {
      local_b8 = 1;
      while( true ) {
        iVar6 = -(local_f0 - local_e8);
        iVar3 = local_f0 - local_e8;
        if (-1 < iVar6) {
          iVar3 = iVar6;
        }
        if (iVar3 <= local_b8) break;
        bVar1 = FUN_00108bce(param_1);
        cVar2 = FUN_001071b2(param_1,local_e8 + local_b8,iStack_e4 + local_b8,
                             (int)CONCAT71(extraout_var_03,bVar1));
        if (cVar2 == '\x01') {
          local_c9 = 1;
        }
        local_b8 = local_b8 + 1;
      }
    }
    else if ((local_e8 < local_f0) && (iStack_ec < iStack_e4)) {
      local_b4 = 1;
      while( true ) {
        iVar6 = -(local_f0 - local_e8);
        iVar3 = local_f0 - local_e8;
        if (-1 < iVar6) {
          iVar3 = iVar6;
        }
        if (iVar3 <= local_b4) break;
        bVar1 = FUN_00108bce(param_1);
        cVar2 = FUN_001071b2(param_1,local_e8 + local_b4,iStack_e4 - local_b4,
                             (int)CONCAT71(extraout_var_04,bVar1));
        if (cVar2 == '\x01') {
          local_c9 = 1;
        }
        local_b4 = local_b4 + 1;
      }
    }
    else if ((local_f0 < local_e8) && (iStack_e4 < iStack_ec)) {
      local_b0 = 1;
      while( true ) {
        iVar6 = -(local_f0 - local_e8);
        iVar3 = local_f0 - local_e8;
        if (-1 < iVar6) {
          iVar3 = iVar6;
        }
        if (iVar3 <= local_b0) break;
        bVar1 = FUN_00108bce(param_1);
        cVar2 = FUN_001071b2(param_1,local_e8 - local_b0,iStack_e4 + local_b0,
                             (int)CONCAT71(extraout_var_05,bVar1));
        if (cVar2 == '\x01') {
          local_c9 = 1;
        }
        local_b0 = local_b0 + 1;
      }
    }
    else {
      if ((local_e8 <= local_f0) || (iStack_e4 <= iStack_ec)) {
        std::operator<<((ostream *)std::cout,"Error. Diagonal move not allowed\n");
        puVar4 = (undefined8 *)__cxa_allocate_exception(8);
        *puVar4 = "Error. Diagonal move not allowed";
        if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
          __cxa_throw(puVar4,char_const*::typeinfo,0);
        }
                    // WARNING: Subroutine does not return
        __stack_chk_fail();
      }
      local_ac = 1;
      while( true ) {
        iVar6 = -(local_f0 - local_e8);
        iVar3 = local_f0 - local_e8;
        if (-1 < iVar6) {
          iVar3 = iVar6;
        }
        if (iVar3 <= local_ac) break;
        bVar1 = FUN_00108bce(param_1);
        cVar2 = FUN_001071b2(param_1,local_e8 - local_ac,iStack_e4 - local_ac,
                             (int)CONCAT71(extraout_var_06,bVar1));
        if (cVar2 == '\x01') {
          local_c9 = 1;
        }
        local_ac = local_ac + 1;
      }
    }
  }
  else if (param_4 < 3) {
    if (param_4 == 0) {
      if (iStack_e4 == iStack_ec) {
        std::operator<<((ostream *)std::cout,
                        "Error. Movement is horizontal but column is the same\n");
      }
      else if (iStack_e4 < iStack_ec) {
        while (local_c8 = iStack_e4 + 1, local_c8 < iStack_ec) {
          bVar1 = FUN_00108bce(param_1);
          cVar2 = FUN_001071b2(param_1,local_e8,local_c8,(int)CONCAT71(extraout_var,bVar1));
          iStack_e4 = local_c8;
          if (cVar2 == '\x01') {
            local_c9 = 1;
          }
        }
      }
      else {
        while (local_c4 = iStack_e4 + -1, iStack_ec < local_c4) {
          bVar1 = FUN_00108bce(param_1);
          cVar2 = FUN_001071b2(param_1,local_e8,local_c4,(int)CONCAT71(extraout_var_00,bVar1));
          iStack_e4 = local_c4;
          if (cVar2 == '\x01') {
            local_c9 = 1;
          }
        }
      }
    }
    else if (param_4 == 1) {
      if (local_e8 == local_f0) {
        std::operator<<((ostream *)std::cout,"Error. Movement is vertical but row is the same\n");
        puVar4 = (undefined8 *)__cxa_allocate_exception(8);
        *puVar4 = "Error. Movement is vertical but row is the same";
        if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
          __cxa_throw(puVar4,char_const*::typeinfo,0);
        }
                    // WARNING: Subroutine does not return
        __stack_chk_fail();
      }
      if (local_e8 < local_f0) {
        while (local_c0 = local_e8 + 1, local_c0 < local_f0) {
          bVar1 = FUN_00108bce(param_1);
          cVar2 = FUN_001071b2(param_1,local_c0,iStack_e4,(int)CONCAT71(extraout_var_01,bVar1));
          local_e8 = local_c0;
          if (cVar2 == '\x01') {
            local_c9 = 1;
          }
        }
      }
      else {
        while (local_bc = local_e8 + -1, local_f0 < local_bc) {
          bVar1 = FUN_00108bce(param_1);
          cVar2 = FUN_001071b2(param_1,local_bc,iStack_e4,(int)CONCAT71(extraout_var_02,bVar1));
          local_e8 = local_bc;
          if (cVar2 == '\x01') {
            local_c9 = 1;
          }
        }
      }
    }
  }
  if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
    return local_c9;
  }
                    // WARNING: Subroutine does not return
  __stack_chk_fail();
}



undefined8 FUN_00108398(long param_1)

{
  char cVar1;
  bool bVar2;
  int iVar3;
  ulong uVar4;
  char *pcVar5;
  string *psVar6;
  ostream *poVar7;
  long lVar8;
  undefined8 uVar9;
  long in_FS_OFFSET;
  allocator local_138 [32];
  string local_118 [32];
  string local_f8 [32];
  string local_d8 [32];
  string local_b8 [152];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  uVar4 = FUN_001098ee(param_1 + 0x40);
  std::__cxx11::string::string(local_118,"",local_138);
  FUN_00109ad4();
  pcVar5 = (char *)std::__cxx11::string::operator[](param_1 + (uVar4 + 0x2d) * 0x20);
  iVar3 = toupper((int)*pcVar5);
  std::__cxx11::string::operator+=(local_118,(char)iVar3);
  std::__cxx11::string::string(local_f8,"",local_138);
  FUN_00109ad4();
  pcVar5 = (char *)std::__cxx11::string::operator[](param_1 + (uVar4 + 0x2d) * 0x20);
  iVar3 = toupper((int)*pcVar5);
  std::__cxx11::string::operator+=(local_f8,(char)iVar3);
  pcVar5 = (char *)std::__cxx11::string::operator[](param_1 + (uVar4 + 0x2d) * 0x20);
  std::__cxx11::string::operator+=(local_f8,(char)((*pcVar5 + -0x2e) % 8) + '1');
  psVar6 = (string *)FUN_0010991c(param_1 + 0x40,uVar4 - 1);
  FUN_001093d2(local_b8,psVar6);
  std::__cxx11::string::string(local_d8,local_b8);
  poVar7 = std::operator<<((ostream *)std::cout,"***{{{");
  poVar7 = (ostream *)std::ostream::operator<<(poVar7,uVar4);
  poVar7 = std::operator<<(poVar7,"|");
  poVar7 = (ostream *)std::ostream::operator<<(poVar7,0x28);
  poVar7 = std::operator<<(poVar7,"|");
  poVar7 = (ostream *)std::ostream::operator<<(poVar7,*(int *)(param_1 + 0x102c));
  std::operator<<(poVar7,"}}}***\n");
  fflush(stdout);
  if ((0x27 < uVar4) && (*(int *)(param_1 + 0x102c) == 1)) {
    uVar9 = 1;
    goto LAB_001086fc;
  }
  if (*(int *)(param_1 + 0x102c) == 1) {
    uVar9 = 0;
    goto LAB_001086fc;
  }
  lVar8 = std::__cxx11::string::find(local_d8,(ulong)local_f8);
  if (lVar8 == -1) {
LAB_001086e7:
    bVar2 = false;
  }
  else {
    pcVar5 = (char *)std::__cxx11::string::operator[]((ulong)local_d8);
    cVar1 = *pcVar5;
    pcVar5 = (char *)std::__cxx11::string::operator[]((ulong)local_118);
    if (cVar1 != *pcVar5) goto LAB_001086e7;
    bVar2 = true;
  }
  if (bVar2) {
    uVar9 = 0;
  }
  else {
    uVar9 = 1;
  }
LAB_001086fc:
  std::__cxx11::string::~string(local_d8);
  FUN_0010943c(local_b8);
  std::__cxx11::string::~string(local_f8);
  std::__cxx11::string::~string(local_118);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return uVar9;
}



bool FUN_0010882a(long param_1,int param_2,char *param_3)

{
  int iVar1;
  long in_FS_OFFSET;
  undefined8 local_b0;
  char local_a8 [152];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  if ((param_3 == (char *)0x0) || (iVar1 = toupper((int)*param_3), iVar1 != 0x4b)) {
    local_b0 = FUN_001089e8(param_1,param_2);
  }
  else {
    local_b0 = *(undefined8 *)(param_3 + 0xc);
  }
  FUN_0010632e((undefined8 *)local_a8,param_1,(int)local_b0,local_b0._4_4_,param_2,param_3);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return local_a8[0] == '\x01';
}



void FUN_0010893a(long param_1,char *param_2)

{
  int iVar1;
  
  iVar1 = FUN_00108bb6(param_1);
  FUN_0010882a(param_1,iVar1,param_2);
  return;
}



void FUN_00108970(long param_1,char param_2,undefined8 param_3,undefined8 param_4)

{
  long in_FS_OFFSET;
  char local_28 [4];
  undefined8 local_24;
  undefined8 local_1c;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_28[0] = param_2;
  local_24 = param_3;
  local_1c = param_4;
  FUN_0010893a(param_1,local_28);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 FUN_001089e8(long param_1,int param_2)

{
  long lVar1;
  char cVar2;
  char cVar3;
  long in_FS_OFFSET;
  undefined4 local_20;
  undefined4 local_1c;
  undefined8 local_18;
  
  lVar1 = *(long *)(in_FS_OFFSET + 0x28);
  if (param_2 == 0) {
    cVar2 = 'K';
  }
  else {
    cVar2 = 'k';
  }
  local_18 = 0;
  for (local_20 = 0; local_20 < 8; local_20 = local_20 + 1) {
    for (local_1c = 0; local_1c < 8; local_1c = local_1c + 1) {
      cVar3 = FUN_0010586a(param_1,local_20,local_1c);
      if (cVar2 == cVar3) {
        local_18 = CONCAT44(local_1c,local_20);
      }
    }
  }
  if (lVar1 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return local_18;
}



void FUN_00108a92(undefined8 param_1,undefined1 *param_2,undefined4 param_3,undefined4 param_4,
                 undefined4 param_5,char param_6)

{
  int iVar1;
  
  *param_2 = 1;
  *(int *)(param_2 + 4) = *(int *)(param_2 + 4) + 1;
  *(undefined4 *)(param_2 + (long)(*(int *)(param_2 + 4) + -1) * 0x10 + 8) = param_3;
  *(undefined4 *)(param_2 + (long)(*(int *)(param_2 + 4) + -1) * 0x10 + 0xc) = param_4;
  *(undefined4 *)(param_2 + (long)(*(int *)(param_2 + 4) + -1) * 0x10 + 0x10) = param_5;
  iVar1 = toupper((int)param_6);
  param_2[(long)(*(int *)(param_2 + 4) + -1) * 0x10 + 0x14] = (char)iVar1;
  return;
}



void FUN_00108b60(long param_1)

{
  if (*(int *)(param_1 + 0x102c) == 0) {
    *(undefined4 *)(param_1 + 0x102c) = 1;
  }
  else {
    *(undefined4 *)(param_1 + 0x102c) = 0;
  }
  return;
}



undefined1 FUN_00108b9c(long param_1)

{
  return *(undefined1 *)(param_1 + 0x1030);
}



undefined4 FUN_00108bb6(long param_1)

{
  return *(undefined4 *)(param_1 + 0x102c);
}



bool FUN_00108bce(long param_1)

{
  int iVar1;
  
  iVar1 = FUN_00108bb6(param_1);
  return iVar1 == 0;
}



void FUN_00108c08(undefined8 param_1,ulong param_2,int *param_3,int *param_4,undefined1 *param_5)

{
  char *pcVar1;
  undefined1 *puVar2;
  
  pcVar1 = (char *)std::__cxx11::string::operator[](param_2);
  param_3[1] = (int)*pcVar1;
  pcVar1 = (char *)std::__cxx11::string::operator[](param_2);
  *param_3 = (int)*pcVar1;
  pcVar1 = (char *)std::__cxx11::string::operator[](param_2);
  param_4[1] = (int)*pcVar1;
  pcVar1 = (char *)std::__cxx11::string::operator[](param_2);
  *param_4 = (int)*pcVar1;
  param_3[1] = param_3[1] + -0x41;
  param_4[1] = param_4[1] + -0x41;
  *param_3 = *param_3 + -0x31;
  *param_4 = *param_4 + -0x31;
  if (param_5 != (undefined1 *)0x0) {
    pcVar1 = (char *)std::__cxx11::string::operator[](param_2);
    if (*pcVar1 == '=') {
      puVar2 = (undefined1 *)std::__cxx11::string::operator[](param_2);
      *param_5 = *puVar2;
    }
    else {
      *param_5 = 0x20;
    }
  }
  return;
}



void FUN_00108d28(long param_1,string *param_2)

{
  int iVar1;
  long lVar2;
  string *psVar3;
  long in_FS_OFFSET;
  string local_68 [32];
  string asStack_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  lVar2 = std::__cxx11::string::length();
  if (lVar2 == 5) {
    std::__cxx11::string::operator+=(param_2,"  ");
  }
  iVar1 = FUN_00108bb6(param_1);
  if (iVar1 == 0) {
    FUN_0010946c(local_68);
    std::__cxx11::string::operator=(local_68,param_2);
    std::__cxx11::string::operator=(asStack_48,"");
    FUN_0010994a((long *)(param_1 + 0x40),local_68);
    FUN_0010943c(local_68);
  }
  else {
    lVar2 = FUN_001098ee(param_1 + 0x40);
    psVar3 = (string *)FUN_0010991c(param_1 + 0x40,lVar2 + -1);
    FUN_001093d2(local_68,psVar3);
    std::__cxx11::string::operator=(asStack_48,param_2);
    FUN_00109a4a(param_1 + 0x40);
    FUN_0010994a((long *)(param_1 + 0x40),local_68);
    FUN_0010943c(local_68);
  }
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



string * FUN_00108ef2(string *param_1,long param_2)

{
  int iVar1;
  long lVar2;
  string *psVar3;
  
  std::__cxx11::string::string(param_1);
  iVar1 = FUN_00108bb6(param_2);
  if (iVar1 == 1) {
    lVar2 = FUN_001098ee(param_2 + 0x40);
    psVar3 = (string *)FUN_0010991c(param_2 + 0x40,lVar2 + -1);
    std::__cxx11::string::operator=(param_1,psVar3);
  }
  else {
    lVar2 = FUN_001098ee(param_2 + 0x40);
    lVar2 = FUN_0010991c(param_2 + 0x40,lVar2 + -1);
    std::__cxx11::string::operator=(param_1,(string *)(lVar2 + 0x20));
  }
  return param_1;
}



void FUN_00108fc8(long param_1)

{
  int iVar1;
  long lVar2;
  string *psVar3;
  long in_FS_OFFSET;
  string local_68 [32];
  string asStack_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  iVar1 = FUN_00108bb6(param_1);
  if (iVar1 == 0) {
    FUN_00109a4a(param_1 + 0x40);
  }
  else {
    lVar2 = FUN_001098ee(param_1 + 0x40);
    psVar3 = (string *)FUN_0010991c(param_1 + 0x40,lVar2 + -1);
    FUN_001093d2(local_68,psVar3);
    std::__cxx11::string::operator=(asStack_48,"");
    FUN_00109a4a(param_1 + 0x40);
    FUN_0010994a((long *)(param_1 + 0x40),local_68);
    FUN_0010943c(local_68);
  }
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 FUN_001090e6(undefined8 param_1,undefined8 param_2)

{
  return param_2;
}



void FUN_001090fc(void)

{
  return;
}



undefined8 FUN_0010910f(ulong param_1)

{
  undefined1 auVar1 [16];
  undefined8 uVar2;
  
  if (param_1 < 0x200) {
    auVar1._8_8_ = 0;
    auVar1._0_8_ = param_1;
    uVar2 = SUB168((ZEXT816(0) << 0x40 | ZEXT816(0x200)) / auVar1,0);
  }
  else {
    uVar2 = 1;
  }
  return uVar2;
}



void FUN_0010913c(undefined1 *param_1)

{
  *param_1 = 0x4b;
  param_1[1] = 0x20;
  param_1[2] = 0x20;
  param_1[3] = 0x20;
  param_1[4] = 0x20;
  param_1[5] = 0x20;
  param_1[6] = 0x20;
  param_1[7] = 0x50;
  param_1[8] = 0x20;
  param_1[9] = 0x20;
  param_1[10] = 0x20;
  param_1[0xb] = 0x20;
  param_1[0xc] = 0x20;
  param_1[0xd] = 0x20;
  param_1[0xe] = 0x20;
  param_1[0xf] = 0x20;
  param_1[0x10] = 0x70;
  param_1[0x11] = 0x70;
  param_1[0x12] = 0x70;
  param_1[0x13] = 0x70;
  param_1[0x14] = 0x70;
  param_1[0x15] = 0x70;
  param_1[0x16] = 0x70;
  param_1[0x17] = 0x70;
  param_1[0x18] = 0x70;
  param_1[0x19] = 0x70;
  param_1[0x1a] = 0x70;
  param_1[0x1b] = 0x70;
  param_1[0x1c] = 0x70;
  param_1[0x1d] = 0x70;
  param_1[0x1e] = 0x70;
  param_1[0x1f] = 0x70;
  param_1[0x20] = 0x6e;
  param_1[0x21] = 0x6e;
  param_1[0x22] = 0x6e;
  param_1[0x23] = 0x6e;
  param_1[0x24] = 0x6e;
  param_1[0x25] = 0x6e;
  param_1[0x26] = 0x6e;
  param_1[0x27] = 0x6e;
  param_1[0x28] = 0x62;
  param_1[0x29] = 0x62;
  param_1[0x2a] = 0x62;
  param_1[0x2b] = 0x62;
  param_1[0x2c] = 0x62;
  param_1[0x2d] = 0x62;
  param_1[0x2e] = 0x62;
  param_1[0x2f] = 0x62;
  param_1[0x30] = 0x72;
  param_1[0x31] = 0x72;
  param_1[0x32] = 0x72;
  param_1[0x33] = 0x72;
  param_1[0x34] = 0x72;
  param_1[0x35] = 0x72;
  param_1[0x36] = 0x72;
  param_1[0x37] = 0x72;
  param_1[0x38] = 0x71;
  param_1[0x39] = 0x71;
  param_1[0x3a] = 0x71;
  param_1[0x3b] = 0x71;
  param_1[0x3c] = 0x6b;
  param_1[0x3d] = 0x71;
  param_1[0x3e] = 0x71;
  param_1[0x3f] = 0x71;
  return;
}



void FUN_0010934a(long *param_1)

{
  FUN_001094c4(param_1);
  return;
}



void FUN_0010936a(void)

{
  FUN_00109ad4();
  return;
}



void FUN_00109392(undefined8 *param_1)

{
  FUN_00109618(param_1);
  return;
}



void FUN_001093b2(undefined8 *param_1)

{
  FUN_00109392(param_1);
  return;
}



void FUN_001093d2(string *param_1,string *param_2)

{
  std::__cxx11::string::string(param_1,param_2);
  std::__cxx11::string::string(param_1 + 0x20,param_2 + 0x20);
  return;
}



void FUN_0010943c(string *param_1)

{
  std::__cxx11::string::~string(param_1 + 0x20);
  std::__cxx11::string::~string(param_1);
  return;
}



void FUN_0010946c(string *param_1)

{
  std::__cxx11::string::string(param_1);
  std::__cxx11::string::string(param_1 + 0x20);
  return;
}



void FUN_0010949c(void)

{
  FUN_0010a9ec();
  return;
}



void FUN_001094c4(long *param_1)

{
  FUN_00109ae4(param_1);
  FUN_00109b16(param_1,0);
  return;
}



void FUN_00109518(long *param_1)

{
  if (*param_1 != 0) {
    FUN_00109d1c(param_1,(undefined8 *)param_1[5],(undefined8 *)(param_1[9] + 8));
    FUN_00109d68(param_1,(void *)*param_1,param_1[1]);
  }
  FUN_0010949c();
  return;
}



void FUN_00109584(long *param_1)

{
  long in_FS_OFFSET;
  undefined8 local_68 [4];
  undefined8 local_48 [5];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_00109e52(param_1);
  FUN_00109e20(local_48,(long)param_1);
  FUN_00109dee(local_68,(long)param_1);
  FUN_00109eb6(param_1,local_68,local_48);
  FUN_00109518(param_1);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_00109618(undefined8 *param_1)

{
  FUN_00109f36(param_1);
  return;
}



void FUN_0010964a(undefined8 *param_1)

{
  FUN_00109f68(param_1,(void *)*param_1);
  FUN_0010936a();
  return;
}



void FUN_00109692(undefined8 *param_1)

{
  FUN_00109fba(param_1);
  FUN_0010ade9();
  FUN_0010964a(param_1);
  return;
}



void FUN_001096ec(long *param_1)

{
  FUN_00109fcc((long)param_1,*param_1);
  return;
}



void FUN_00109716(long param_1)

{
  long in_FS_OFFSET;
  undefined8 local_38 [5];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_00109dee(local_38,param_1);
  FUN_0010a03e(param_1,local_38);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_00109772(long *param_1,undefined8 param_2)

{
  long lVar1;
  undefined8 uVar2;
  undefined1 *puVar3;
  undefined1 *puVar4;
  
  if (param_1[1] == param_1[2]) {
    uVar2 = FUN_0010a118((long)param_1);
    FUN_0010a1ae(param_1,uVar2,param_2);
  }
  else {
    lVar1 = param_1[1];
    uVar2 = FUN_0010ae13(param_2);
    puVar3 = (undefined1 *)FUN_001090e6(1,lVar1);
    puVar4 = (undefined1 *)FUN_0010ae13(uVar2);
    *puVar3 = *puVar4;
    param_1[1] = param_1[1] + 1;
  }
  return;
}



void FUN_0010983e(long param_1)

{
  long in_FS_OFFSET;
  long local_20;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_20 = FUN_0010a118(param_1);
  local_18 = FUN_0010a616(&local_20,1);
  FUN_0010a67c(&local_18);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_001098a4(long param_1)

{
  *(long *)(param_1 + 8) = *(long *)(param_1 + 8) + -1;
  return;
}



void FUN_001098ee(long param_1)

{
  FUN_0010a691((long *)(param_1 + 0x30),(long *)(param_1 + 0x10));
  return;
}



void FUN_0010991c(long param_1,long param_2)

{
  FUN_0010a71e((undefined8 *)(param_1 + 0x10),param_2);
  return;
}



void FUN_0010994a(long *param_1,undefined8 param_2)

{
  long lVar1;
  undefined8 uVar2;
  string *psVar3;
  string *psVar4;
  
  if (param_1[6] == param_1[8] + -0x40) {
    FUN_0010a77a(param_1,param_2);
  }
  else {
    lVar1 = param_1[6];
    uVar2 = FUN_0010b135(param_2);
    psVar3 = (string *)FUN_001090e6(0x40,lVar1);
    psVar4 = (string *)FUN_0010b135(uVar2);
    FUN_001093d2(psVar3,psVar4);
    param_1[6] = param_1[6] + 0x40;
  }
  return;
}



void FUN_00109a4a(long param_1)

{
  string *psVar1;
  
  if (*(long *)(param_1 + 0x30) == *(long *)(param_1 + 0x38)) {
    FUN_0010a906(param_1);
  }
  else {
    *(long *)(param_1 + 0x30) = *(long *)(param_1 + 0x30) + -0x40;
    psVar1 = *(string **)(param_1 + 0x30);
    FUN_00109e52(param_1);
    FUN_0010943c(psVar1);
  }
  return;
}



void FUN_00109ad4(void)

{
  return;
}



void FUN_00109ae4(undefined8 *param_1)

{
  FUN_0010a9a2(param_1);
  return;
}



void FUN_00109b16(long *param_1,ulong param_2)

{
  ulong uVar1;
  ulong *puVar2;
  long lVar3;
  long in_FS_OFFSET;
  ulong local_48;
  ulong local_40;
  long local_38;
  undefined8 *local_30;
  undefined8 *local_28;
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  uVar1 = FUN_0010910f(0x40);
  local_38 = param_2 / uVar1 + 1;
  local_40 = param_2 / uVar1 + 3;
  local_48 = 8;
  puVar2 = FUN_0010a9fb(&local_48,&local_40);
  param_1[1] = *puVar2;
  lVar3 = FUN_0010aa2a(param_1,param_1[1]);
  *param_1 = lVar3;
  local_30 = (undefined8 *)(((ulong)(param_1[1] - local_38) >> 1) * 8 + *param_1);
  local_28 = local_30 + local_38;
  FUN_0010aae6(param_1,local_30,local_28);
  FUN_0010ab72((long)(param_1 + 2),local_30);
  FUN_0010ab72((long)(param_1 + 6),local_28 + -1);
  param_1[2] = param_1[3];
  lVar3 = param_1[7];
  uVar1 = FUN_0010910f(0x40);
  param_1[6] = lVar3 + (param_2 % uVar1) * 0x40;
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_00109d1c(undefined8 param_1,undefined8 *param_2,undefined8 *param_3)

{
  undefined8 *local_10;
  
  for (local_10 = param_2; local_10 < param_3; local_10 = local_10 + 1) {
    FUN_0010abc6(param_1,(void *)*local_10);
  }
  return;
}



void FUN_00109d68(undefined8 param_1,void *param_2,undefined8 param_3)

{
  long in_FS_OFFSET;
  undefined1 local_21;
  void *local_20;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010ac14(&local_21,param_1);
  local_20 = param_2;
  local_18 = param_3;
  FUN_0010b276(&local_21,param_2);
  FUN_0010b266();
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 * FUN_00109dee(undefined8 *param_1,long param_2)

{
  FUN_00109e64(param_1,(undefined8 *)(param_2 + 0x10));
  return param_1;
}



undefined8 * FUN_00109e20(undefined8 *param_1,long param_2)

{
  FUN_00109e64(param_1,(undefined8 *)(param_2 + 0x30));
  return param_1;
}



undefined8 FUN_00109e52(undefined8 param_1)

{
  return param_1;
}



void FUN_00109e64(undefined8 *param_1,undefined8 *param_2)

{
  *param_1 = *param_2;
  param_1[1] = param_2[1];
  param_1[2] = param_2[2];
  param_1[3] = param_2[3];
  return;
}



void FUN_00109eb6(undefined8 param_1,undefined8 *param_2,undefined8 *param_3)

{
  long in_FS_OFFSET;
  long local_58 [4];
  long local_38 [5];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_00109e64(local_38,param_3);
  FUN_00109e64(local_58,param_2);
  FUN_0010ac52(param_1,local_58,local_38);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_00109f36(undefined8 *param_1)

{
  *param_1 = 0;
  param_1[1] = 0;
  param_1[2] = 0;
  return;
}



void FUN_00109f68(undefined8 param_1,void *param_2)

{
  if (param_2 != (void *)0x0) {
    FUN_0010b2b2(param_1,param_2);
  }
  return;
}



undefined8 FUN_00109fba(undefined8 param_1)

{
  return param_1;
}



void FUN_00109fcc(long param_1,long param_2)

{
  if (*(long *)(param_1 + 8) != param_2) {
    FUN_00109fba(param_1);
    FUN_0010ade9();
    *(long *)(param_1 + 8) = param_2;
  }
  return;
}



void FUN_0010a03e(long param_1,undefined8 *param_2)

{
  undefined8 uVar1;
  long in_FS_OFFSET;
  undefined8 local_68 [4];
  undefined8 local_48 [5];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_00109e52(param_1);
  FUN_00109e20(local_68,param_1);
  FUN_00109e64(local_48,param_2);
  FUN_00109eb6(param_1,local_48,local_68);
  FUN_00109d1c(param_1,(undefined8 *)(param_2[3] + 8),(undefined8 *)(*(long *)(param_1 + 0x48) + 8))
  ;
  uVar1 = param_2[1];
  *(undefined8 *)(param_1 + 0x30) = *param_2;
  *(undefined8 *)(param_1 + 0x38) = uVar1;
  uVar1 = param_2[3];
  *(undefined8 *)(param_1 + 0x40) = param_2[2];
  *(undefined8 *)(param_1 + 0x48) = uVar1;
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 FUN_0010a118(long param_1)

{
  long in_FS_OFFSET;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010ae26(&local_18,(undefined8 *)(param_1 + 8));
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return local_18;
}



void FUN_0010a168(void)

{
  long lVar1;
  long in_FS_OFFSET;
  
  lVar1 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010a19e();
  if (lVar1 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 FUN_0010a19e(void)

{
  return 1;
}



void FUN_0010a1ae(long *param_1,undefined8 param_2,undefined8 param_3)

{
  char cVar1;
  undefined1 *puVar2;
  undefined1 *puVar3;
  undefined8 *puVar4;
  long in_FS_OFFSET;
  undefined8 local_e8;
  long *local_e0;
  undefined8 local_d8;
  long local_d0;
  ulong local_c8;
  void *local_c0;
  long local_b8;
  long local_b0;
  long local_a8;
  long *local_a0;
  long local_98;
  undefined8 local_90;
  long *local_88;
  long local_80;
  undefined8 local_78;
  void *local_70;
  long local_68;
  undefined8 local_60;
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  local_e8 = param_2;
  local_e0 = param_1;
  local_c8 = FUN_0010ae48(param_1,1,"vector::_M_realloc_insert");
  local_c0 = (void *)*local_e0;
  local_b8 = local_e0[1];
  local_d8 = FUN_0010af4c(local_e0);
  local_b0 = FUN_0010af98(&local_e8,&local_d8);
  local_d0 = FUN_0010afda(local_e0,local_c8);
  local_a8 = local_d0;
  local_90 = FUN_0010ae13(param_3);
  local_98 = local_a8 + local_b0;
  local_a0 = local_e0;
  local_78 = FUN_0010ae13(local_90);
  local_88 = local_a0;
  local_80 = local_98;
  puVar2 = (undefined1 *)FUN_001090e6(1,local_98);
  puVar3 = (undefined1 *)FUN_0010ae13(local_78);
  *puVar2 = *puVar3;
  local_d0 = 0;
  cVar1 = FUN_0010a168();
  if (cVar1 == '\0') {
    FUN_00109fba(local_e0);
    puVar4 = (undefined8 *)FUN_0010b05e(&local_e8);
    local_d0 = FUN_0010b070(local_c0,*puVar4,local_a8);
    local_d0 = local_d0 + 1;
    FUN_00109fba(local_e0);
    puVar4 = (undefined8 *)FUN_0010b05e(&local_e8);
    local_d0 = FUN_0010b070(*puVar4,local_b8,local_d0);
  }
  else {
    FUN_00109fba(local_e0);
    puVar4 = (undefined8 *)FUN_0010b05e(&local_e8);
    local_d0 = FUN_0010b027(local_c0,*puVar4,local_a8);
    local_d0 = local_d0 + 1;
    FUN_00109fba(local_e0);
    puVar4 = (undefined8 *)FUN_0010b05e(&local_e8);
    local_d0 = FUN_0010b027(*puVar4,local_b8,local_d0);
  }
  cVar1 = FUN_0010a168();
  if (cVar1 != '\x01') {
    local_60 = FUN_00109fba(local_e0);
    local_70 = local_c0;
    local_68 = local_b8;
    FUN_0010ade9();
  }
  FUN_00109f68(local_e0,local_c0);
  *local_e0 = local_a8;
  local_e0[1] = local_d0;
  local_e0[2] = local_a8 + local_c8;
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 FUN_0010a616(long *param_1,long param_2)

{
  long in_FS_OFFSET;
  long local_20;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_20 = *param_1 - param_2;
  FUN_0010ae26(&local_18,&local_20);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return local_18;
}



undefined8 FUN_0010a67c(undefined8 *param_1)

{
  return *param_1;
}



long FUN_0010a691(long *param_1,long *param_2)

{
  long lVar1;
  
  lVar1 = FUN_0010b0c7();
  return (param_2[2] - *param_2 >> 6) +
         ((param_1[3] - param_2[3] >> 3) - (ulong)(param_1[3] != 0)) * lVar1 +
         (*param_1 - param_1[1] >> 6);
}



void FUN_0010a71e(undefined8 *param_1,long param_2)

{
  long in_FS_OFFSET;
  long local_38 [5];
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010b0db(local_38,param_1,param_2);
  FUN_0010b120(local_38);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_0010a77a(long *param_1,undefined8 param_2)

{
  long lVar1;
  long lVar2;
  undefined8 uVar3;
  string *psVar4;
  string *psVar5;
  
  lVar1 = FUN_001098ee((long)param_1);
  lVar2 = FUN_0010b148(param_1);
  if (lVar1 == lVar2) {
    std::__throw_length_error("cannot create std::deque larger than max_size()");
  }
  FUN_0010b16e(param_1,1);
  lVar1 = param_1[9];
  uVar3 = FUN_0010b1d4(param_1);
  *(undefined8 *)(lVar1 + 8) = uVar3;
  uVar3 = FUN_0010b135(param_2);
  lVar1 = param_1[6];
  uVar3 = FUN_0010b135(uVar3);
  psVar4 = (string *)FUN_001090e6(0x40,lVar1);
  psVar5 = (string *)FUN_0010b135(uVar3);
  FUN_001093d2(psVar4,psVar5);
  FUN_0010ab72((long)(param_1 + 6),(undefined8 *)(param_1[9] + 8));
  param_1[6] = param_1[7];
  return;
}



void FUN_0010a906(long param_1)

{
  string *psVar1;
  
  FUN_0010abc6(param_1,*(void **)(param_1 + 0x38));
  FUN_0010ab72(param_1 + 0x30,(undefined8 *)(*(long *)(param_1 + 0x48) + -8));
  *(long *)(param_1 + 0x30) = *(long *)(param_1 + 0x40) + -0x40;
  psVar1 = *(string **)(param_1 + 0x30);
  FUN_00109e52(param_1);
  FUN_0010943c(psVar1);
  return;
}



void FUN_0010a9a2(undefined8 *param_1)

{
  *param_1 = 0;
  param_1[1] = 0;
  FUN_0010b216(param_1 + 2);
  FUN_0010b216(param_1 + 6);
  return;
}



void FUN_0010a9ec(void)

{
  return;
}



ulong * FUN_0010a9fb(ulong *param_1,ulong *param_2)

{
  if (*param_1 < *param_2) {
    param_1 = param_2;
  }
  return param_1;
}



undefined8 FUN_0010aa2a(undefined8 param_1,ulong param_2)

{
  undefined8 uVar1;
  long in_FS_OFFSET;
  undefined1 local_29;
  ulong local_28;
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010ac14(&local_29,param_1);
  local_28 = param_2;
  uVar1 = FUN_0010b7a2(&local_29,param_2);
  FUN_0010b266();
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return uVar1;
}



void FUN_0010aae6(undefined8 param_1,undefined8 *param_2,undefined8 *param_3)

{
  undefined8 uVar1;
  undefined8 *local_20;
  
  for (local_20 = param_2; local_20 < param_3; local_20 = local_20 + 1) {
    uVar1 = FUN_0010b1d4(param_1);
    *local_20 = uVar1;
  }
  return;
}



void FUN_0010ab72(long param_1,undefined8 *param_2)

{
  long lVar1;
  long lVar2;
  
  *(undefined8 **)(param_1 + 0x18) = param_2;
  *(undefined8 *)(param_1 + 8) = *param_2;
  lVar1 = *(long *)(param_1 + 8);
  lVar2 = FUN_0010b0c7();
  *(long *)(param_1 + 0x10) = lVar1 + lVar2 * 0x40;
  return;
}



void FUN_0010abc6(undefined8 param_1,void *param_2)

{
  FUN_0010910f(0x40);
  FUN_0010b80c(param_1,param_2);
  return;
}



undefined8 FUN_0010ac14(undefined8 param_1,undefined8 param_2)

{
  FUN_0010b254(param_2);
  return param_1;
}



void FUN_0010ac52(undefined8 param_1,long *param_2,long *param_3)

{
  long lVar1;
  long lVar2;
  long *local_80;
  
  local_80 = (long *)param_2[3];
  while (local_80 = local_80 + 1, local_80 < (long *)param_3[3]) {
    FUN_00109e52(param_1);
    lVar1 = *local_80;
    lVar2 = FUN_0010b29d();
    FUN_0010b833(*local_80,lVar1 + lVar2 * 0x40);
  }
  if (param_2[3] == param_3[3]) {
    FUN_00109e52(param_1);
    FUN_0010b833(*param_2,*param_3);
  }
  else {
    FUN_00109e52(param_1);
    FUN_0010b833(*param_2,param_2[2]);
    FUN_00109e52(param_1);
    FUN_0010b833(param_3[1],*param_3);
  }
  return;
}



void FUN_0010ade9(void)

{
  FUN_0010b2d9();
  return;
}



undefined8 FUN_0010ae13(undefined8 param_1)

{
  return param_1;
}



void FUN_0010ae26(undefined8 *param_1,undefined8 *param_2)

{
  *param_1 = *param_2;
  return;
}



ulong FUN_0010ae48(long *param_1,ulong param_2,char *param_3)

{
  long lVar1;
  long lVar2;
  ulong *puVar3;
  ulong uVar4;
  ulong uVar5;
  long in_FS_OFFSET;
  ulong local_48;
  long *local_40;
  ulong local_30;
  ulong local_28;
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  local_48 = param_2;
  local_40 = param_1;
  lVar1 = FUN_0010b2ec(param_1);
  lVar2 = FUN_0010b312(local_40);
  if ((ulong)(lVar1 - lVar2) < local_48) {
    if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
      __stack_chk_fail();
    }
    std::__throw_length_error(param_3);
  }
  lVar1 = FUN_0010b312(local_40);
  local_30 = FUN_0010b312(local_40);
  puVar3 = FUN_0010a9fb(&local_30,&local_48);
  local_28 = *puVar3 + lVar1;
  uVar4 = FUN_0010b312(local_40);
  if ((local_28 < uVar4) || (uVar5 = FUN_0010b2ec(local_40), uVar4 = local_28, uVar5 < local_28)) {
    uVar4 = FUN_0010b2ec(local_40);
  }
  if (local_20 == *(long *)(in_FS_OFFSET + 0x28)) {
    return uVar4;
  }
                    // WARNING: Subroutine does not return
  __stack_chk_fail();
}



undefined8 FUN_0010af4c(undefined8 *param_1)

{
  long in_FS_OFFSET;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010ae26(&local_18,param_1);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return local_18;
}



long FUN_0010af98(undefined8 param_1,undefined8 param_2)

{
  long lVar1;
  long *plVar2;
  
  plVar2 = (long *)FUN_0010b05e(param_1);
  lVar1 = *plVar2;
  plVar2 = (long *)FUN_0010b05e(param_2);
  return lVar1 - *plVar2;
}



undefined8 FUN_0010afda(undefined8 param_1,ulong param_2)

{
  undefined8 uVar1;
  
  if (param_2 == 0) {
    uVar1 = 0;
  }
  else {
    uVar1 = FUN_0010b8f0(param_1,param_2);
  }
  return uVar1;
}



void FUN_0010b027(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  FUN_0010b335(param_1,param_2,param_3);
  return;
}



undefined8 FUN_0010b05e(undefined8 param_1)

{
  return param_1;
}



void FUN_0010b070(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  undefined8 uVar1;
  undefined8 uVar2;
  
  uVar1 = FUN_0010b36b(param_2);
  uVar2 = FUN_0010b36b(param_1);
  FUN_0010b3b7(uVar2,uVar1,param_3);
  return;
}



void FUN_0010b0c7(void)

{
  FUN_0010910f(0x40);
  return;
}



long * FUN_0010b0db(long *param_1,undefined8 *param_2,long param_3)

{
  FUN_00109e64(param_1,param_2);
  FUN_0010b3ec(param_1,param_3);
  return param_1;
}



undefined8 FUN_0010b120(undefined8 *param_1)

{
  return *param_1;
}



undefined8 FUN_0010b135(undefined8 param_1)

{
  return param_1;
}



void FUN_0010b148(undefined8 param_1)

{
  undefined8 uVar1;
  
  uVar1 = FUN_0010b254(param_1);
  FUN_0010b4fd(uVar1);
  return;
}



void FUN_0010b16e(long *param_1,ulong param_2)

{
  if ((ulong)(param_1[1] - (param_1[9] - *param_1 >> 3)) < param_2 + 1) {
    FUN_0010b57e(param_1,param_2,'\0');
  }
  return;
}



void FUN_0010b1d4(undefined8 param_1)

{
  ulong uVar1;
  
  uVar1 = FUN_0010910f(0x40);
  FUN_0010badc(param_1,uVar1);
  return;
}



void FUN_0010b216(undefined8 *param_1)

{
  *param_1 = 0;
  param_1[1] = 0;
  param_1[2] = 0;
  param_1[3] = 0;
  return;
}



undefined8 FUN_0010b254(undefined8 param_1)

{
  return param_1;
}



void FUN_0010b266(void)

{
  return;
}



void FUN_0010b276(undefined8 param_1,void *param_2)

{
  operator_delete(param_2);
  return;
}



void FUN_0010b29d(void)

{
  FUN_0010910f(0x40);
  return;
}



void FUN_0010b2b2(undefined8 param_1,void *param_2)

{
  operator_delete(param_2);
  return;
}



void FUN_0010b2d9(void)

{
  return;
}



void FUN_0010b2ec(undefined8 param_1)

{
  undefined8 uVar1;
  
  uVar1 = FUN_0010b8de(param_1);
  FUN_0010b85d(uVar1);
  return;
}



long FUN_0010b312(long *param_1)

{
  return param_1[1] - *param_1;
}



void FUN_0010b335(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  FUN_0010b941(param_1,param_2,param_3);
  return;
}



undefined8 FUN_0010b36b(undefined8 param_1)

{
  long in_FS_OFFSET;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  FUN_0010b9a8(&local_18,param_1);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return local_18;
}



void FUN_0010b3b7(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  FUN_0010b9d5(param_1,param_2,param_3);
  return;
}



long * FUN_0010b3ec(long *param_1,long param_2)

{
  bool bVar1;
  ulong uVar2;
  long lVar3;
  ulong uVar4;
  long lVar5;
  
  uVar2 = param_2 + (*param_1 - param_1[1] >> 6);
  if (-1 < (long)uVar2) {
    lVar3 = FUN_0010b0c7();
    if ((long)uVar2 < lVar3) {
      bVar1 = true;
      goto LAB_0010b446;
    }
  }
  bVar1 = false;
LAB_0010b446:
  if (bVar1) {
    *param_1 = param_2 * 0x40 + *param_1;
  }
  else {
    if ((long)uVar2 < 1) {
      uVar4 = FUN_0010b0c7();
      uVar4 = ~(~uVar2 / uVar4);
    }
    else {
      lVar3 = FUN_0010b0c7();
      uVar4 = (long)uVar2 / lVar3;
    }
    FUN_0010ab72((long)param_1,(undefined8 *)(uVar4 * 8 + param_1[3]));
    lVar3 = param_1[1];
    lVar5 = FUN_0010b0c7();
    *param_1 = lVar3 + (uVar2 - lVar5 * uVar4) * 0x40;
  }
  return param_1;
}



ulong FUN_0010b4fd(undefined8 param_1)

{
  ulong *puVar1;
  long in_FS_OFFSET;
  ulong local_38 [3];
  undefined8 local_20;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_38[0] = 0x7fffffffffffffff;
  local_38[1] = 0x1ffffffffffffff;
  local_38[2] = param_1;
  local_20 = param_1;
  local_18 = param_1;
  puVar1 = FUN_0010ba0e(local_38,local_38 + 1);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return *puVar1;
}



void FUN_0010b57e(long *param_1,ulong param_2,char param_3)

{
  long lVar1;
  ulong *puVar2;
  ulong local_58;
  long *local_50;
  undefined8 *local_40;
  long local_38;
  long local_30;
  ulong local_28;
  long local_20;
  
  local_38 = (param_1[9] - param_1[5] >> 3) + 1;
  local_30 = local_38 + param_2;
  local_58 = param_2;
  local_50 = param_1;
  if ((ulong)(local_30 * 2) < (ulong)param_1[1]) {
    if (param_3 == '\0') {
      lVar1 = 0;
    }
    else {
      lVar1 = param_2 << 3;
    }
    local_40 = (undefined8 *)(lVar1 + ((ulong)(param_1[1] - local_30) >> 1) * 8 + *param_1);
    if (local_40 < (undefined8 *)param_1[5]) {
      FUN_0010ba3d(param_1[5],param_1[9] + 8,local_40);
    }
    else {
      FUN_0010ba8c(param_1[5],param_1[9] + 8,local_40 + local_38);
    }
  }
  else {
    lVar1 = param_1[1];
    puVar2 = FUN_0010a9fb((ulong *)(param_1 + 1),&local_58);
    local_28 = *puVar2 + lVar1 + 2;
    local_20 = FUN_0010aa2a(local_50,local_28);
    if (param_3 == '\0') {
      lVar1 = 0;
    }
    else {
      lVar1 = local_58 << 3;
    }
    local_40 = (undefined8 *)(local_20 + (local_28 - local_30 >> 1) * 8 + lVar1);
    FUN_0010ba3d(local_50[5],local_50[9] + 8,local_40);
    FUN_00109d68(local_50,(void *)*local_50,local_50[1]);
    *local_50 = local_20;
    local_50[1] = local_28;
  }
  FUN_0010ab72((long)(local_50 + 2),local_40);
  FUN_0010ab72((long)(local_50 + 6),local_40 + local_38 + -1);
  return;
}



void FUN_0010b7a2(undefined8 param_1,ulong param_2)

{
  if (0xfffffffffffffff < param_2) {
    if (0x1fffffffffffffff < param_2) {
      std::__throw_bad_array_new_length();
    }
    std::__throw_bad_alloc();
  }
  operator_new(param_2 << 3);
  return;
}



void FUN_0010b80c(undefined8 param_1,void *param_2)

{
  operator_delete(param_2);
  return;
}



void FUN_0010b833(long param_1,long param_2)

{
  FUN_0010bb46(param_1,param_2);
  return;
}



ulong FUN_0010b85d(undefined8 param_1)

{
  ulong *puVar1;
  long in_FS_OFFSET;
  ulong local_38 [3];
  undefined8 local_20;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_38[0] = 0x7fffffffffffffff;
  local_38[1] = 0x7fffffffffffffff;
  local_38[2] = param_1;
  local_20 = param_1;
  local_18 = param_1;
  puVar1 = FUN_0010ba0e(local_38,local_38 + 1);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return *puVar1;
}



undefined8 FUN_0010b8de(undefined8 param_1)

{
  return param_1;
}



void FUN_0010b8f0(undefined8 param_1,ulong param_2)

{
  if (0x7fffffffffffffff < param_2) {
    std::__throw_bad_alloc();
  }
  operator_new(param_2);
  return;
}



void FUN_0010b941(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  void *pvVar1;
  long lVar2;
  void *pvVar3;
  
  pvVar1 = (void *)FUN_0010bb83(param_3);
  lVar2 = FUN_0010bb83(param_2);
  pvVar3 = (void *)FUN_0010bb83(param_1);
  FUN_0010bb95(pvVar3,lVar2,pvVar1);
  return;
}



void FUN_0010b9a8(undefined8 *param_1,undefined8 param_2)

{
  undefined8 *puVar1;
  undefined8 local_18;
  undefined8 *local_10;
  
  local_18 = param_2;
  local_10 = param_1;
  puVar1 = (undefined8 *)FUN_0010bbe8(&local_18);
  *local_10 = *puVar1;
  return;
}



void FUN_0010b9d5(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  FUN_0010bbfa(param_1,param_2,param_3);
  return;
}



ulong * FUN_0010ba0e(ulong *param_1,ulong *param_2)

{
  if (*param_2 < *param_1) {
    param_1 = param_2;
  }
  return param_1;
}



void FUN_0010ba3d(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  undefined8 uVar1;
  undefined8 uVar2;
  
  uVar1 = FUN_0010bc2b(param_2);
  uVar2 = FUN_0010bc2b(param_1);
  FUN_0010bc3d(uVar2,uVar1,param_3);
  return;
}



void FUN_0010ba8c(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  undefined8 uVar1;
  undefined8 uVar2;
  
  uVar1 = FUN_0010bc2b(param_2);
  uVar2 = FUN_0010bc2b(param_1);
  FUN_0010bcab(uVar2,uVar1,param_3);
  return;
}



void FUN_0010badc(undefined8 param_1,ulong param_2)

{
  if (0x1ffffffffffffff < param_2) {
    if (0x3ffffffffffffff < param_2) {
      std::__throw_bad_array_new_length();
    }
    std::__throw_bad_alloc();
  }
  operator_new(param_2 << 6);
  return;
}



void FUN_0010bb46(long param_1,long param_2)

{
  string *psVar1;
  undefined8 local_10;
  
  for (local_10 = param_1; local_10 != param_2; local_10 = local_10 + 0x40) {
    psVar1 = (string *)FUN_0010bd19(local_10);
    FUN_0010bd2b(psVar1);
  }
  return;
}



undefined8 FUN_0010bb83(undefined8 param_1)

{
  return param_1;
}



long FUN_0010bb95(void *param_1,long param_2,void *param_3)

{
  size_t __n;
  
  __n = param_2 - (long)param_1;
  if (0 < (long)__n) {
    memmove(param_3,param_1,__n);
  }
  return (long)param_3 + __n;
}



undefined8 FUN_0010bbe8(undefined8 param_1)

{
  return param_1;
}



void FUN_0010bbfa(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  FUN_0010bd4a(param_1,param_2,param_3);
  return;
}



undefined8 FUN_0010bc2b(undefined8 param_1)

{
  return param_1;
}



void FUN_0010bc3d(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  undefined8 *puVar1;
  long lVar2;
  undefined8 *puVar3;
  undefined8 uVar4;
  undefined8 local_30;
  undefined8 local_28;
  undefined8 local_20;
  
  local_30 = param_3;
  local_28 = param_2;
  local_20 = param_1;
  puVar1 = (undefined8 *)FUN_0010bd99(param_3);
  lVar2 = FUN_0010bd99(local_28);
  puVar3 = (undefined8 *)FUN_0010bd99(local_20);
  uVar4 = FUN_0010bdab(puVar3,lVar2,puVar1);
  FUN_0010bddc(&local_30,uVar4);
  return;
}



void FUN_0010bcab(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  long lVar1;
  long lVar2;
  undefined8 *puVar3;
  undefined8 uVar4;
  undefined8 local_30;
  undefined8 local_28;
  undefined8 local_20;
  
  local_30 = param_3;
  local_28 = param_2;
  local_20 = param_1;
  lVar1 = FUN_0010bd99(param_3);
  lVar2 = FUN_0010bd99(local_28);
  puVar3 = (undefined8 *)FUN_0010bd99(local_20);
  uVar4 = FUN_0010bdf2(puVar3,lVar2,lVar1);
  FUN_0010bddc(&local_30,uVar4);
  return;
}



undefined8 FUN_0010bd19(undefined8 param_1)

{
  return param_1;
}



void FUN_0010bd2b(string *param_1)

{
  FUN_0010943c(param_1);
  return;
}



void FUN_0010bd4a(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  undefined8 uVar1;
  undefined8 uVar2;
  
  uVar1 = FUN_0010be23(param_2);
  uVar2 = FUN_0010be23(param_1);
  FUN_0010be49(uVar2,uVar1,param_3);
  return;
}



undefined8 FUN_0010bd99(undefined8 param_1)

{
  return param_1;
}



void FUN_0010bdab(undefined8 *param_1,long param_2,undefined8 *param_3)

{
  FUN_0010beb7(param_1,param_2,param_3);
  return;
}



undefined8 FUN_0010bddc(undefined8 param_1,undefined8 param_2)

{
  return param_2;
}



void FUN_0010bdf2(undefined8 *param_1,long param_2,long param_3)

{
  FUN_0010bee8(param_1,param_2,param_3);
  return;
}



void FUN_0010be23(undefined8 param_1)

{
  undefined8 uVar1;
  undefined8 local_10;
  
  local_10 = param_1;
  uVar1 = FUN_0010bf1a(&local_10);
  FUN_0010bf2f(uVar1);
  return;
}



void FUN_0010be49(undefined8 param_1,undefined8 param_2,undefined8 param_3)

{
  undefined1 *puVar1;
  long lVar2;
  void *pvVar3;
  undefined8 uVar4;
  undefined8 local_30;
  undefined8 local_28;
  undefined8 local_20;
  
  local_30 = param_3;
  local_28 = param_2;
  local_20 = param_1;
  puVar1 = (undefined1 *)FUN_0010bb83(param_3);
  lVar2 = FUN_0010bb83(local_28);
  pvVar3 = (void *)FUN_0010bb83(local_20);
  uVar4 = FUN_0010bf41(pvVar3,lVar2,puVar1);
  FUN_0010bf72(&local_30,uVar4);
  return;
}



void FUN_0010beb7(undefined8 *param_1,long param_2,undefined8 *param_3)

{
  FUN_0010bf88(param_1,param_2,param_3);
  return;
}



void FUN_0010bee8(undefined8 *param_1,long param_2,long param_3)

{
  FUN_0010c010(param_1,param_2,param_3);
  return;
}



undefined8 FUN_0010bf1a(undefined8 *param_1)

{
  return *param_1;
}



undefined8 FUN_0010bf2f(undefined8 param_1)

{
  return param_1;
}



void FUN_0010bf41(void *param_1,long param_2,undefined1 *param_3)

{
  FUN_0010c0af(param_1,param_2,param_3);
  return;
}



undefined8 FUN_0010bf72(undefined8 param_1,undefined8 param_2)

{
  return param_2;
}



undefined8 * FUN_0010bf88(undefined8 *param_1,long param_2,undefined8 *param_3)

{
  long lVar1;
  
  lVar1 = param_2 - (long)param_1 >> 3;
  if (lVar1 < 2) {
    if (lVar1 == 1) {
      FUN_0010c0e0(param_3,param_1);
    }
  }
  else {
    memmove(param_3,param_1,lVar1 * 8);
  }
  return param_3 + lVar1;
}



long FUN_0010c010(undefined8 *param_1,long param_2,long param_3)

{
  long lVar1;
  
  lVar1 = param_2 - (long)param_1 >> 3;
  if (lVar1 < 2) {
    if (lVar1 == 1) {
      FUN_0010c0e0((undefined8 *)(param_3 + -8),param_1);
    }
  }
  else {
    memmove((void *)(lVar1 * -8 + param_3),param_1,lVar1 * 8);
  }
  return param_3 + lVar1 * -8;
}



void FUN_0010c0af(void *param_1,long param_2,undefined1 *param_3)

{
  FUN_0010c101(param_1,param_2,param_3);
  return;
}



void FUN_0010c0e0(undefined8 *param_1,undefined8 *param_2)

{
  *param_1 = *param_2;
  return;
}



undefined1 * FUN_0010c101(void *param_1,long param_2,undefined1 *param_3)

{
  size_t __n;
  
  __n = param_2 - (long)param_1;
  if ((long)__n < 2) {
    if (__n == 1) {
      FUN_0010c175(param_3,param_1);
    }
  }
  else {
    memmove(param_3,param_1,__n);
  }
  return param_3 + __n;
}



void FUN_0010c175(undefined1 *param_1,undefined8 param_2)

{
  undefined1 *puVar1;
  
  puVar1 = (undefined1 *)FUN_0010c1a1(param_2);
  *param_1 = *puVar1;
  return;
}



undefined8 FUN_0010c1a1(undefined8 param_1)

{
  return param_1;
}



void FUN_0010c1b3(string *param_1)

{
  std::__cxx11::string::operator=((string *)&DAT_001163e0,param_1);
  return;
}



void FUN_0010c1dc(string *param_1)

{
  std::__cxx11::string::operator+=((string *)&DAT_001163e0,param_1);
  return;
}



void FUN_0010c205(void)

{
  system("clear");
  return;
}



void FUN_0010c21f(void)

{
  std::operator<<((ostream *)std::cout,
                  "======================================================================================================================\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||******************************************************************************************************************||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "======================================================================================================================\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||                                                                                                                  ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||     _____    __          __  _       ____            _    _____ _                     ____        _   _          ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||    |  __ \\   \\ \\        / / | |     |  _ \\          | |  / ____| |                   |  _ \\      | | | |         ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||    | |  | |_ _\\ \\  /\\  / /__| |__   | |_) | __ _  __| | | |    | |__   ___  ___ ___  | |_) | ___ | |_| |         ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||    | |  | | \'__\\ \\/  \\/ / _ \\ \'_ \\  |  _ < / _` |/ _` | | |    | \'_ \\ / _ \\/ __/ __| |  _ < / _ \\| __| |         ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||    | |__| | |   \\  /\\  /  __/ |_) | | |_) | (_| | (_| | | |____| | | |  __/\\__ \\__ \\ | |_) | (_) | |_|_|         ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||    |_____/|_|    \\/  \\/ \\___|_.__/  |____/ \\__,_|\\__,_|  \\_____|_| |_|\\___||___/___/ |____/ \\___/ \\__(_)         ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||                                                                                                                  ||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "======================================================================================================================\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "||******************************************************************************************************************||\n"
                 );
  std::operator<<((ostream *)std::cout,
                  "======================================================================================================================\n"
                 );
  std::operator<<((ostream *)std::cout,"\n");
  return;
}



void FUN_0010c3a1(undefined1 param_1)

{
  switch(param_1) {
  case 0x42:
    fflush(stdout);
    system(&DAT_001118d2);
    break;
  case 0x4b:
    fflush(stdout);
    system(&DAT_001118f6);
    break;
  case 0x4e:
    fflush(stdout);
    system(&DAT_001118c6);
    break;
  case 0x50:
    fflush(stdout);
    system(&DAT_001118ba);
    break;
  case 0x51:
    fflush(stdout);
    system(&DAT_001118ea);
    break;
  case 0x52:
    fflush(stdout);
    system(&DAT_001118de);
    break;
  case 0x62:
    fflush(stdout);
    system(&DAT_0011191a);
    break;
  case 0x6b:
    fflush(stdout);
    system(&DAT_0011193e);
    break;
  case 0x6e:
    fflush(stdout);
    system(&DAT_0011190e);
    break;
  case 0x70:
    fflush(stdout);
    system(&DAT_00111902);
    break;
  case 0x71:
    fflush(stdout);
    system(&DAT_00111932);
    break;
  case 0x72:
    fflush(stdout);
    system(&DAT_00111926);
  }
  return;
}



void FUN_0010c57c(void)

{
  std::operator<<((ostream *)std::cout,"Commands: (N)ew game\t(M)ove \t(Q)uit \n");
  return;
}



void FUN_0010c5a0(void)

{
  ostream *this;
  
  this = std::operator<<((ostream *)std::cout,(string *)&DAT_001163e0);
  std::ostream::operator<<(this,std::endl<>);
  std::__cxx11::string::operator=((string *)&DAT_001163e0,"");
  return;
}



void FUN_0010c5ef(int param_1,char *param_2,char *param_3,long param_4)

{
  bool bVar1;
  char cVar2;
  undefined1 uVar3;
  ostream *this;
  int local_1c;
  int local_18;
  int local_14;
  int local_10;
  
  for (local_1c = 0; local_1c < 3; local_1c = local_1c + 1) {
    for (local_18 = 0; local_18 < 4; local_18 = local_18 + 1) {
      bVar1 = false;
      for (local_14 = 0; local_14 < 6; local_14 = local_14 + 1) {
        if ((local_1c == 1) && (local_14 == 2)) {
          cVar2 = FUN_0010586a(param_4,param_1,local_18 * 2);
          if (cVar2 == ' ') {
            std::operator<<((ostream *)std::cout,param_2);
          }
          else {
            uVar3 = FUN_0010586a(param_4,param_1,local_18 * 2);
            FUN_0010c3a1(uVar3);
            bVar1 = true;
          }
        }
        else if ((local_1c == 1) && (((local_14 == 3 && (bVar1)) && (param_2 == &DAT_00111a37)))) {
          std::operator<<((ostream *)std::cout,param_3);
        }
        else {
          std::operator<<((ostream *)std::cout,param_2);
        }
      }
      bVar1 = false;
      for (local_10 = 0; local_10 < 6; local_10 = local_10 + 1) {
        if ((local_1c == 1) && (local_10 == 2)) {
          cVar2 = FUN_0010586a(param_4,param_1,local_18 * 2 + 1);
          if (cVar2 == ' ') {
            std::operator<<((ostream *)std::cout,param_3);
          }
          else {
            uVar3 = FUN_0010586a(param_4,param_1,local_18 * 2 + 1);
            FUN_0010c3a1(uVar3);
            bVar1 = true;
          }
        }
        else if (((local_1c == 1) && ((local_10 == 3 && (bVar1)))) && (param_3 == &DAT_00111a37)) {
          std::operator<<((ostream *)std::cout,param_2);
        }
        else {
          std::operator<<((ostream *)std::cout,param_3);
        }
      }
    }
    if (local_1c == 1) {
      this = std::operator<<((ostream *)std::cout,"   ");
      std::ostream::operator<<(this,param_1 + 1);
    }
    std::operator<<((ostream *)std::cout,"\n");
  }
  return;
}



void FUN_0010c853(long param_1)

{
  bool bVar1;
  int iVar2;
  long lVar3;
  ulong uVar4;
  ostream *poVar5;
  char *pcVar6;
  ulong uVar7;
  long in_FS_OFFSET;
  allocator local_69;
  uint local_68;
  uint local_64;
  ulong local_60;
  ulong local_58;
  allocator *local_50;
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  lVar3 = FUN_001098ee(param_1 + 0x40);
  if (lVar3 != 0) {
    std::operator<<((ostream *)std::cout,"Last moves:\n");
    local_60 = FUN_001098ee(param_1 + 0x40);
    local_58 = local_60;
    if (5 < local_60) {
      local_58 = 5;
    }
    local_50 = &local_69;
    std::__cxx11::string::string(local_48,"",&local_69);
    FUN_00109ad4();
    while (uVar4 = local_58 - 1, local_58 != 0) {
      local_58 = uVar4;
      if (local_60 < 10) {
        std::__cxx11::string::operator=(local_48," ");
      }
      poVar5 = std::operator<<((ostream *)std::cout,local_48);
      poVar5 = (ostream *)std::ostream::operator<<(poVar5,local_60);
      poVar5 = std::operator<<(poVar5," ..... ");
      FUN_0010991c(param_1 + 0x40,local_60 - 1);
      pcVar6 = (char *)std::__cxx11::string::c_str();
      poVar5 = std::operator<<(poVar5,pcVar6);
      poVar5 = std::operator<<(poVar5," | ");
      FUN_0010991c(param_1 + 0x40,local_60 - 1);
      pcVar6 = (char *)std::__cxx11::string::c_str();
      poVar5 = std::operator<<(poVar5,pcVar6);
      std::operator<<(poVar5,"\n");
      local_60 = local_60 - 1;
    }
    local_58 = uVar4;
    std::operator<<((ostream *)std::cout,"\n");
    std::__cxx11::string::~string(local_48);
  }
  lVar3 = FUN_0010b312((long *)(param_1 + 0x90));
  if (lVar3 == 0) {
    lVar3 = FUN_0010b312((long *)(param_1 + 0xa8));
    if (lVar3 == 0) {
      bVar1 = false;
      goto LAB_0010ca70;
    }
  }
  bVar1 = true;
LAB_0010ca70:
  if (bVar1) {
    std::operator<<((ostream *)std::cout,"---------------------------------------------\n");
    std::operator<<((ostream *)std::cout,"WHITE captured: ");
    local_68 = 0;
    while( true ) {
      uVar7 = (ulong)local_68;
      uVar4 = FUN_0010b312((long *)(param_1 + 0x90));
      if (uVar4 <= uVar7) break;
      pcVar6 = (char *)FUN_0010cdbc((long *)(param_1 + 0x90),(ulong)local_68);
      poVar5 = std::operator<<((ostream *)std::cout,*pcVar6);
      std::operator<<(poVar5," ");
      local_68 = local_68 + 1;
    }
    std::operator<<((ostream *)std::cout,"\n");
    std::operator<<((ostream *)std::cout,"black captured: ");
    local_64 = 0;
    while( true ) {
      uVar7 = (ulong)local_64;
      uVar4 = FUN_0010b312((long *)(param_1 + 0xa8));
      if (uVar4 <= uVar7) break;
      pcVar6 = (char *)FUN_0010cdbc((long *)(param_1 + 0xa8),(ulong)local_64);
      poVar5 = std::operator<<((ostream *)std::cout,*pcVar6);
      std::operator<<(poVar5," ");
      local_64 = local_64 + 1;
    }
    std::operator<<((ostream *)std::cout,"\n");
    std::operator<<((ostream *)std::cout,"---------------------------------------------\n");
  }
  poVar5 = std::operator<<((ostream *)std::cout,"Current turn: ");
  iVar2 = FUN_00108bb6(param_1);
  if (iVar2 == 0) {
    pcVar6 = "WHITE (upper case)";
  }
  else {
    pcVar6 = "BLACK (lower case)";
  }
  poVar5 = std::operator<<(poVar5,pcVar6);
  std::operator<<(poVar5,"\n\n");
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_0010ccce(long param_1)

{
  uint local_c;
  
  std::operator<<((ostream *)std::cout,"   A     B     C     D     E     F     G     H\n\n");
  for (local_c = 7; -1 < (int)local_c; local_c = local_c - 1) {
    if ((local_c & 1) == 0) {
      FUN_0010c5ef(local_c,&DAT_00111a37," ",param_1);
    }
    else {
      FUN_0010c5ef(local_c," ",&DAT_00111a37,param_1);
    }
  }
  std::operator<<((ostream *)std::cout,"\n   A     B     C     D     E     F     G     H\n");
  return;
}



void FUN_0010cd70(void)

{
  std::__cxx11::string::string((string *)&DAT_001163e0);
  __cxa_atexit(std::__cxx11::string::~string,&DAT_001163e0,&PTR_LOOP_00116008);
  return;
}



void _INIT_1(void)

{
  FUN_0010cd70();
  return;
}



long FUN_0010cdbc(long *param_1,long param_2)

{
  return param_2 + *param_1;
}



uint FUN_0010cddc(undefined8 param_1,undefined8 param_2,undefined1 *param_3,undefined1 *param_4,
                 undefined1 *param_5)

{
  long lVar1;
  char cVar2;
  bool bVar3;
  char cVar4;
  bool bVar5;
  int iVar6;
  undefined8 uVar7;
  undefined7 extraout_var;
  undefined7 extraout_var_00;
  ostream *poVar8;
  undefined7 extraout_var_01;
  undefined7 extraout_var_02;
  int iVar9;
  int iVar10;
  uint unaff_EBX;
  long in_FS_OFFSET;
  int local_118;
  int iStack_114;
  int local_110;
  int iStack_10c;
  bool local_fc;
  int local_e8;
  int local_e4;
  int local_e0;
  int local_dc;
  string local_d8 [32];
  string local_b8 [152];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  local_fc = false;
  iStack_10c = (int)((ulong)param_1 >> 0x20);
  local_110 = (int)param_1;
  cVar2 = FUN_0010586a(DAT_00116400,local_110,iStack_10c);
  iVar6 = toupper((int)cVar2);
  local_118 = (int)param_2;
  iStack_114 = (int)((ulong)param_2 >> 0x20);
  switch(iVar6) {
  case 0x42:
    iVar9 = -(local_118 - local_110);
    iVar6 = local_118 - local_110;
    if (-1 < iVar9) {
      iVar6 = iVar9;
    }
    iVar10 = -(iStack_114 - iStack_10c);
    iVar9 = iStack_114 - iStack_10c;
    if (-1 < iVar10) {
      iVar9 = iVar10;
    }
    if ((iVar6 == iVar9) && (cVar4 = FUN_00107938(DAT_00116400,param_1,param_2,2), cVar4 != '\0')) {
      local_fc = true;
    }
    break;
  default:
    poVar8 = std::operator<<((ostream *)std::cout,"!!!!Should not reach here. Invalid piece: ");
    poVar8 = std::operator<<(poVar8,cVar2);
    std::operator<<(poVar8,"\n\n\n");
    break;
  case 0x4b:
    if (local_118 == local_110) {
      iVar9 = -(iStack_114 - iStack_10c);
      iVar6 = iStack_114 - iStack_10c;
      if (-1 < iVar9) {
        iVar6 = iVar9;
      }
      if (iVar6 != 1) goto LAB_0010d6a0;
LAB_0010da4c:
      local_fc = true;
    }
    else {
LAB_0010d6a0:
      if (iStack_114 == iStack_10c) {
        iVar9 = -(local_118 - local_110);
        iVar6 = local_118 - local_110;
        if (-1 < iVar9) {
          iVar6 = iVar9;
        }
        if (iVar6 == 1) goto LAB_0010da4c;
      }
      iVar9 = -(local_118 - local_110);
      iVar6 = local_118 - local_110;
      if (-1 < iVar9) {
        iVar6 = iVar9;
      }
      if (iVar6 == 1) {
        iVar9 = -(iStack_114 - iStack_10c);
        iVar6 = iStack_114 - iStack_10c;
        if (-1 < iVar9) {
          iVar6 = iVar9;
        }
        if (iVar6 == 1) goto LAB_0010da4c;
      }
      if (local_118 == local_110) {
        iVar9 = -(iStack_114 - iStack_10c);
        iVar6 = iStack_114 - iStack_10c;
        if (-1 < iVar9) {
          iVar6 = iVar9;
        }
        if (iVar6 == 2) {
          cVar4 = FUN_0010893a(DAT_00116400,(char *)0x0);
          if (cVar4 == '\x01') {
            unaff_EBX = 0;
            goto LAB_0010dbbd;
          }
          cVar4 = FUN_00107938(DAT_00116400,param_1,param_2,0);
          lVar1 = DAT_00116400;
          if (cVar4 == '\0') {
            unaff_EBX = 0;
            goto LAB_0010dbbd;
          }
          if (iStack_10c < iStack_114) {
            bVar3 = FUN_0010397a(cVar2);
            cVar4 = FUN_0010582c(lVar1,3,(int)CONCAT71(extraout_var,bVar3));
            lVar1 = DAT_00116400;
            if (cVar4 == '\0') {
              std::__cxx11::string::string
                        (local_b8,"Castling to the king side is not allowed.\n",
                         (allocator *)&local_e0);
              FUN_0010c1b3(local_b8);
              std::__cxx11::string::~string(local_b8);
              FUN_00109ad4();
              unaff_EBX = 0;
              goto LAB_0010dbbd;
            }
            iVar6 = FUN_00108bb6(DAT_00116400);
            FUN_0010632e((undefined8 *)local_b8,lVar1,local_110,iStack_10c + 1,iVar6,
                         (undefined1 *)0x0);
            if (local_b8[0] == (string)0x0) {
              *param_4 = 1;
              *(int *)(param_4 + 4) = local_110;
              *(int *)(param_4 + 8) = iStack_10c + 3;
              *(int *)(param_4 + 0xc) = local_118;
              *(int *)(param_4 + 0x10) = iStack_10c + 1;
              local_fc = true;
            }
          }
          else {
            bVar3 = FUN_0010397a(cVar2);
            cVar4 = FUN_0010582c(lVar1,2,(int)CONCAT71(extraout_var_00,bVar3));
            lVar1 = DAT_00116400;
            if (cVar4 == '\0') {
              std::__cxx11::string::string
                        (local_b8,"Castling to the queen side is not allowed.\n",
                         (allocator *)&local_e0);
              FUN_0010c1b3(local_b8);
              std::__cxx11::string::~string(local_b8);
              FUN_00109ad4();
              unaff_EBX = 0;
              goto LAB_0010dbbd;
            }
            iVar6 = FUN_00108bb6(DAT_00116400);
            FUN_0010632e((undefined8 *)local_b8,lVar1,local_110,iStack_10c + -1,iVar6,
                         (undefined1 *)0x0);
            if (local_b8[0] == (string)0x0) {
              *param_4 = 1;
              *(int *)(param_4 + 4) = local_110;
              *(int *)(param_4 + 8) = iStack_10c + -4;
              *(int *)(param_4 + 0xc) = local_118;
              *(int *)(param_4 + 0x10) = iStack_10c + -1;
              local_fc = true;
            }
          }
        }
      }
    }
    break;
  case 0x4e:
    iVar9 = -(local_118 - local_110);
    iVar6 = local_118 - local_110;
    if (-1 < iVar9) {
      iVar6 = iVar9;
    }
    if (iVar6 == 2) {
      iVar9 = -(iStack_114 - iStack_10c);
      iVar6 = iStack_114 - iStack_10c;
      if (-1 < iVar9) {
        iVar6 = iVar9;
      }
      if (iVar6 == 1) {
        local_fc = true;
        break;
      }
    }
    iVar9 = -(local_118 - local_110);
    iVar6 = local_118 - local_110;
    if (-1 < iVar9) {
      iVar6 = iVar9;
    }
    if (iVar6 == 1) {
      iVar9 = -(iStack_114 - iStack_10c);
      iVar6 = iStack_114 - iStack_10c;
      if (-1 < iVar9) {
        iVar6 = iVar9;
      }
      if (iVar6 == 2) {
        local_fc = true;
      }
    }
    break;
  case 0x50:
    if (iStack_114 == iStack_10c) {
      uVar7 = FUN_001039a8(cVar2);
      if ((((char)uVar7 == '\0') || (local_118 != local_110 + 1)) &&
         ((uVar7 = FUN_001039cc(cVar2), (char)uVar7 == '\0' || (local_118 != local_110 + -1)))) {
        bVar3 = false;
      }
      else {
        bVar3 = true;
      }
      if (bVar3) {
        cVar4 = FUN_0010586a(DAT_00116400,local_118,iStack_114);
        if (cVar4 == ' ') {
          local_fc = true;
        }
      }
      else {
        uVar7 = FUN_001039a8(cVar2);
        if ((((char)uVar7 == '\0') || (local_118 != local_110 + 2)) &&
           ((uVar7 = FUN_001039cc(cVar2), (char)uVar7 == '\0' || (local_118 != local_110 + -2)))) {
          bVar3 = false;
        }
        else {
          bVar3 = true;
        }
        if (!bVar3) {
          unaff_EBX = 0;
          goto LAB_0010dbbd;
        }
        uVar7 = FUN_001039a8(cVar2);
        if ((char)uVar7 == '\0') {
          cVar4 = FUN_0010586a(DAT_00116400,local_118 + 1,iStack_114);
          if (((cVar4 == ' ') &&
              (cVar4 = FUN_0010586a(DAT_00116400,local_118,iStack_114), cVar4 == ' ')) &&
             (local_110 == 6)) {
            bVar3 = true;
          }
          else {
            bVar3 = false;
          }
          if (bVar3) {
            local_fc = true;
          }
        }
        else {
          cVar4 = FUN_0010586a(DAT_00116400,local_118 + -1,iStack_114);
          if (((cVar4 == ' ') &&
              (cVar4 = FUN_0010586a(DAT_00116400,local_118,iStack_114), cVar4 == ' ')) &&
             (local_110 == 1)) {
            bVar3 = true;
          }
          else {
            bVar3 = false;
          }
          if (bVar3) {
            local_fc = true;
          }
        }
      }
    }
    else {
      uVar7 = FUN_001039a8(cVar2);
      if ((((char)uVar7 == '\0') || (local_110 != 4)) || (local_118 != 5)) {
LAB_0010d0c7:
        uVar7 = FUN_001039cc(cVar2);
        if ((((char)uVar7 != '\0') && (local_110 == 3)) && (local_118 == 2)) {
          iVar9 = -(iStack_114 - iStack_10c);
          iVar6 = iStack_114 - iStack_10c;
          if (-1 < iVar9) {
            iVar6 = iVar9;
          }
          if (iVar6 == 1) goto LAB_0010d109;
        }
        bVar3 = false;
      }
      else {
        iVar9 = -(iStack_114 - iStack_10c);
        iVar6 = iStack_114 - iStack_10c;
        if (-1 < iVar9) {
          iVar6 = iVar9;
        }
        if (iVar6 != 1) goto LAB_0010d0c7;
LAB_0010d109:
        bVar3 = true;
      }
      if (bVar3) {
        FUN_00108ef2(local_d8,DAT_00116400);
        lVar1 = DAT_00116400;
        std::__cxx11::string::string(local_b8,local_d8);
        FUN_00108c08(lVar1,(ulong)local_b8,&local_e8,&local_e0,(undefined1 *)0x0);
        std::__cxx11::string::~string(local_b8);
        cVar4 = FUN_0010586a(DAT_00116400,local_e0,local_dc);
        iVar6 = toupper((int)cVar4);
        if (iVar6 == 0x50) {
          iVar9 = -(local_e0 - local_e8);
          iVar6 = local_e0 - local_e8;
          if (-1 < iVar9) {
            iVar6 = iVar9;
          }
          if (iVar6 == 2) {
            iVar9 = -(local_e4 - iStack_10c);
            iVar6 = local_e4 - iStack_10c;
            if (-1 < iVar9) {
              iVar6 = iVar9;
            }
            if (iVar6 == 1) {
              std::operator<<((ostream *)std::cout,"En passant move!\n");
              local_fc = true;
              *param_3 = 1;
              *(int *)(param_3 + 4) = local_e0;
              *(int *)(param_3 + 8) = local_dc;
            }
          }
          bVar3 = true;
        }
        else {
          unaff_EBX = 0;
          bVar3 = false;
        }
        std::__cxx11::string::~string(local_d8);
        if (!bVar3) goto LAB_0010dbbd;
      }
      else {
        iVar9 = -(iStack_114 - iStack_10c);
        iVar6 = iStack_114 - iStack_10c;
        if (-1 < iVar9) {
          iVar6 = iVar9;
        }
        if (iVar6 != 1) {
          unaff_EBX = 0;
          goto LAB_0010dbbd;
        }
        uVar7 = FUN_001039a8(cVar2);
        if ((((char)uVar7 == '\0') || (local_118 != local_110 + 1)) &&
           ((uVar7 = FUN_001039cc(cVar2), (char)uVar7 == '\0' || (local_118 != local_110 + -1)))) {
          bVar3 = false;
        }
        else {
          bVar3 = true;
        }
        if ((bVar3) && (cVar4 = FUN_0010586a(DAT_00116400,local_118,iStack_114), cVar4 != ' ')) {
          local_fc = true;
          std::operator<<((ostream *)std::cout,"Pawn captured a piece!\n");
        }
      }
    }
    uVar7 = FUN_001039a8(cVar2);
    if ((((char)uVar7 == '\0') || (local_118 != 7)) &&
       ((uVar7 = FUN_001039cc(cVar2), (char)uVar7 == '\0' || (local_118 != 0)))) {
      bVar3 = false;
    }
    else {
      bVar3 = true;
    }
    if (bVar3) {
      std::operator<<((ostream *)std::cout,"Pawn must be promoted!\n");
      *param_5 = 1;
    }
    break;
  case 0x51:
    if ((local_118 == local_110) && (iStack_114 != iStack_10c)) {
      cVar4 = FUN_00107938(DAT_00116400,param_1,param_2,0);
      if (cVar4 != '\0') {
        local_fc = true;
      }
    }
    else if ((local_118 == local_110) || (iStack_114 != iStack_10c)) {
      iVar9 = -(local_118 - local_110);
      iVar6 = local_118 - local_110;
      if (-1 < iVar9) {
        iVar6 = iVar9;
      }
      iVar10 = -(iStack_114 - iStack_10c);
      iVar9 = iStack_114 - iStack_10c;
      if (-1 < iVar10) {
        iVar9 = iVar10;
      }
      if ((iVar6 == iVar9) && (cVar4 = FUN_00107938(DAT_00116400,param_1,param_2,2), cVar4 != '\0'))
      {
        local_fc = true;
      }
    }
    else {
      cVar4 = FUN_00107938(DAT_00116400,param_1,param_2,1);
      if (cVar4 != '\0') {
        local_fc = true;
      }
    }
    break;
  case 0x52:
    if ((local_118 == local_110) && (iStack_114 != iStack_10c)) {
      cVar4 = FUN_00107938(DAT_00116400,param_1,param_2,0);
      local_fc = cVar4 != '\0';
    }
    else if ((local_118 != local_110) &&
            ((iStack_114 == iStack_10c &&
             (cVar4 = FUN_00107938(DAT_00116400,param_1,param_2,1), cVar4 != '\0')))) {
      local_fc = true;
    }
  }
  if (local_fc == false) {
    std::operator<<((ostream *)std::cout,"Piece is not allowed to move to that square\n");
    unaff_EBX = 0;
  }
  else {
    bVar3 = FUN_001078f6(DAT_00116400,local_118,iStack_114);
    if (bVar3) {
      cVar4 = FUN_0010586a(DAT_00116400,local_118,iStack_114);
      bVar3 = FUN_0010397a(cVar2);
      bVar5 = FUN_0010397a(cVar4);
      if ((int)CONCAT71(extraout_var_01,bVar3) == (int)CONCAT71(extraout_var_02,bVar5)) {
        std::operator<<((ostream *)std::cout,
                        "Position is already taken by a piece of the same color\n");
        unaff_EBX = 0;
        goto LAB_0010dbbd;
      }
    }
    cVar2 = FUN_00108970(DAT_00116400,cVar2,param_1,param_2);
    if (cVar2 == '\x01') {
      std::operator<<((ostream *)std::cout,"Move would put player\'s king in check\n");
      unaff_EBX = 0;
    }
    else {
      unaff_EBX = (uint)local_fc;
    }
  }
LAB_0010dbbd:
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return unaff_EBX;
}



void FUN_0010dcd1(undefined8 param_1,undefined8 param_2,char *param_3,char *param_4,char *param_5,
                 char param_6)

{
  bool bVar1;
  bool bVar2;
  undefined7 extraout_var;
  undefined7 extraout_var_00;
  undefined8 *puVar3;
  long in_FS_OFFSET;
  int local_98;
  int iStack_94;
  int local_90;
  int iStack_8c;
  allocator local_7b;
  char local_7a;
  char local_79;
  allocator *local_78;
  allocator *local_70;
  string local_68 [32];
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  if (param_6 != '\x01') {
    iStack_8c = (int)((ulong)param_1 >> 0x20);
    local_90 = (int)param_1;
    local_7a = FUN_0010586a(DAT_00116400,local_90,iStack_8c);
    iStack_94 = (int)((ulong)param_2 >> 0x20);
    local_98 = (int)param_2;
    bVar1 = FUN_001078f6(DAT_00116400,local_98,iStack_94);
    if (bVar1) {
      local_79 = FUN_0010586a(DAT_00116400,local_98,iStack_94);
      bVar1 = FUN_0010397a(local_7a);
      bVar2 = FUN_0010397a(local_79);
      if ((int)CONCAT71(extraout_var,bVar1) == (int)CONCAT71(extraout_var_00,bVar2)) {
        std::operator<<((ostream *)std::cout,"Error. We should not be making this move\n");
        puVar3 = (undefined8 *)__cxa_allocate_exception(8);
        *puVar3 = "Error. We should not be making this move";
        if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
          __stack_chk_fail();
        }
                    // WARNING: Subroutine does not return
        __cxa_throw(puVar3,char_const*::typeinfo,0);
      }
      FUN_001039f0(local_68,local_79);
      FUN_00110bcf(local_48,(char *)local_68);
      FUN_0010c1b3(local_48);
      std::__cxx11::string::~string(local_48);
      std::__cxx11::string::~string(local_68);
    }
    else if (*param_3 == '\x01') {
      local_78 = &local_7b;
      std::__cxx11::string::string(local_48,"Pawn captured by \"en passant\" move!\n",&local_7b);
      FUN_0010c1b3(local_48);
      std::__cxx11::string::~string(local_48);
      FUN_00109ad4();
    }
    if (*param_4 == '\x01') {
      local_70 = &local_7b;
      std::__cxx11::string::string(local_48,"Castling applied!\n",&local_7b);
      FUN_0010c1b3(local_48);
      std::__cxx11::string::~string(local_48);
      FUN_00109ad4();
    }
  }
  FUN_00104f58(DAT_00116400,param_1,param_2,param_3,param_4,param_5);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_0010e04a(void)

{
  void *pvVar1;
  undefined1 *puVar2;
  
  pvVar1 = DAT_00116400;
  if ((DAT_00116400 != (void *)0x0) && (DAT_00116400 != (void *)0x0)) {
    FUN_00104dea((long)DAT_00116400);
    operator_delete(pvVar1);
  }
  puVar2 = operator_new(0x1038);
  FUN_00103b42(puVar2);
  DAT_00116400 = puVar2;
  return;
}



void FUN_0010e0d1(void)

{
  char cVar1;
  long in_FS_OFFSET;
  allocator local_59;
  allocator *local_58;
  allocator *local_50;
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  cVar1 = FUN_00105812(DAT_00116400);
  if (cVar1 == '\0') {
    local_58 = &local_59;
    std::__cxx11::string::string(local_48,"Undo is not possible now!\n",&local_59);
    FUN_0010c1b3(local_48);
    std::__cxx11::string::~string(local_48);
    FUN_00109ad4();
  }
  else {
    FUN_001053c2(DAT_00116400);
    local_50 = &local_59;
    std::__cxx11::string::string(local_48,"Last move was undone\n",&local_59);
    FUN_0010c1b3(local_48);
    std::__cxx11::string::~string(local_48);
    FUN_00109ad4();
  }
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_0010e25e(ulong param_1)

{
  bool bVar1;
  undefined1 uVar2;
  char cVar3;
  int iVar4;
  uint uVar5;
  long lVar6;
  char *pcVar7;
  ulong uVar8;
  undefined8 uVar9;
  long in_FS_OFFSET;
  allocator local_1a7;
  char local_1a6;
  char local_1a5;
  char local_1a4;
  char local_1a3 [3];
  undefined8 local_1a0;
  allocator *local_198;
  allocator *local_190;
  allocator *local_188;
  allocator *local_180;
  allocator *local_178;
  allocator *local_170;
  allocator *local_168;
  allocator *local_160;
  allocator *local_158;
  allocator *local_150;
  allocator *local_148;
  allocator *local_140;
  allocator *local_138;
  allocator *local_130;
  int local_124;
  int iStack_120;
  int local_11c;
  int iStack_118;
  char local_114 [12];
  allocator local_108 [16];
  undefined4 local_f8;
  string local_e8 [32];
  string local_c8 [32];
  string local_a8 [32];
  string local_88 [32];
  string local_68 [32];
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::__cxx11::string::string(local_e8);
  std::operator<<((ostream *)std::cout,"Choose piece to be moved. (example: A1 or b2): ");
  std::__cxx11::string::string(local_c8);
  lVar6 = std::__cxx11::string::length();
  if (lVar6 == 0) {
    std::getline<>((istream *)std::cin,local_c8);
  }
  else {
    pcVar7 = (char *)std::__cxx11::string::operator[](param_1);
    std::__cxx11::string::operator+=(local_c8,*pcVar7);
    pcVar7 = (char *)std::__cxx11::string::operator[](param_1);
    std::__cxx11::string::operator+=(local_c8,*pcVar7);
  }
  uVar8 = std::__cxx11::string::length();
  if (2 < uVar8) {
    local_198 = local_108;
    std::__cxx11::string::string
              (local_48,"You should type only two characters (column and row)\n",local_108);
    FUN_0010c1b3(local_48);
    std::__cxx11::string::~string(local_48);
    FUN_00109ad4();
    goto LAB_0010efa2;
  }
  pcVar7 = (char *)std::__cxx11::string::operator[]((ulong)local_c8);
  iStack_120 = (int)*pcVar7;
  pcVar7 = (char *)std::__cxx11::string::operator[]((ulong)local_c8);
  local_124 = (int)*pcVar7;
  iStack_120 = toupper(iStack_120);
  if ((iStack_120 < 0x41) || (0x48 < iStack_120)) {
    local_190 = local_108;
    std::__cxx11::string::string(local_48,"Invalid column.\n",local_108);
    FUN_0010c1b3(local_48);
    std::__cxx11::string::~string(local_48);
    FUN_00109ad4();
    goto LAB_0010efa2;
  }
  if ((local_124 < 0x30) || (0x38 < local_124)) {
    local_188 = local_108;
    std::__cxx11::string::string(local_48,"Invalid row.\n",local_108);
    FUN_0010c1b3(local_48);
    std::__cxx11::string::~string(local_48);
    FUN_00109ad4();
    goto LAB_0010efa2;
  }
  local_1a5 = FUN_0010586a(DAT_00116400,local_124 + -0x31,iStack_120 + -0x41);
  std::operator<<((ostream *)std::cout,"Piece is ");
  FUN_0010c3a1(local_1a5);
  std::operator<<((ostream *)std::cout,"\n");
  std::__cxx11::string::operator+=(local_e8,local_1a5);
  std::__cxx11::string::operator+=(local_e8,(char)iStack_120);
  std::__cxx11::string::operator+=(local_e8,(char)local_124);
  std::__cxx11::string::operator+=(local_e8,"-");
  iStack_120 = iStack_120 + -0x41;
  local_124 = local_124 + -0x31;
  if (local_1a5 == ' ') {
    local_180 = local_108;
    std::__cxx11::string::string(local_48,"You picked an EMPTY square.\n",local_108);
    FUN_0010c1b3(local_48);
    std::__cxx11::string::~string(local_48);
    FUN_00109ad4();
    goto LAB_0010efa2;
  }
  iVar4 = FUN_00108bb6(DAT_00116400);
  if (iVar4 == 0) {
    uVar8 = FUN_001039a8(local_1a5);
    if ((uVar8 & 0xff) == 0) {
      local_178 = local_108;
      std::__cxx11::string::string
                (local_48,"It is WHITE\'s turn and you picked a BLACK piece\n",local_108);
      FUN_0010c1b3(local_48);
      std::__cxx11::string::~string(local_48);
      FUN_00109ad4();
      goto LAB_0010efa2;
    }
  }
  else {
    uVar8 = FUN_001039cc(local_1a5);
    if ((uVar8 & 0xff) == 0) {
      local_170 = local_108;
      std::__cxx11::string::string
                (local_48,"It is BLACK\'s turn and you picked a WHITE piece\n",local_108);
      FUN_0010c1b3(local_48);
      std::__cxx11::string::~string(local_48);
      FUN_00109ad4();
      goto LAB_0010efa2;
    }
  }
  std::operator<<((ostream *)std::cout,"Move to: ");
  std::__cxx11::string::string(local_a8);
  lVar6 = std::__cxx11::string::length();
  if (lVar6 == 0) {
    std::getline<>((istream *)std::cin,local_a8);
  }
  else {
    pcVar7 = (char *)std::__cxx11::string::operator[](param_1);
    std::__cxx11::string::operator+=(local_a8,*pcVar7);
    pcVar7 = (char *)std::__cxx11::string::operator[](param_1);
    std::__cxx11::string::operator+=(local_a8,*pcVar7);
  }
  uVar8 = std::__cxx11::string::length();
  if (uVar8 < 3) {
    pcVar7 = (char *)std::__cxx11::string::operator[]((ulong)local_a8);
    iStack_118 = (int)*pcVar7;
    pcVar7 = (char *)std::__cxx11::string::operator[]((ulong)local_a8);
    local_11c = (int)*pcVar7;
    iStack_118 = toupper(iStack_118);
    local_1a0 = FUN_001098ee(DAT_00116400 + 0x40);
    local_160 = local_108;
    std::__cxx11::string::string(local_88,"",local_108);
    FUN_00109ad4();
    iVar4 = tolower((int)local_1a5);
    std::__cxx11::string::operator+=(local_88,(char)iVar4);
    pcVar7 = (char *)std::__cxx11::string::operator[]((ulong)local_a8);
    std::__cxx11::string::operator+=(local_88,*pcVar7);
    pcVar7 = (char *)std::__cxx11::string::operator[]((ulong)local_a8);
    std::__cxx11::string::operator+=(local_88,(char)((*pcVar7 + -0x2c) % 8) + '1');
    local_1a6 = '\0';
    uVar9 = FUN_00110c1a();
    if ((char)uVar9 != '\0') {
      local_1a6 = '\x01';
    }
    if ((iStack_118 < 0x41) || (0x48 < iStack_118)) {
      local_158 = local_108;
      std::__cxx11::string::string(local_48,"Invalid column.\n",local_108);
      FUN_0010c1b3(local_48);
      std::__cxx11::string::~string(local_48);
      FUN_00109ad4();
    }
    else if ((local_11c < 0x30) || (0x38 < local_11c)) {
      local_150 = local_108;
      std::__cxx11::string::string(local_48,"Invalid row.\n",local_108);
      FUN_0010c1b3(local_48);
      std::__cxx11::string::~string(local_48);
      FUN_00109ad4();
    }
    else {
      std::__cxx11::string::operator+=(local_e8,(char)iStack_118);
      std::__cxx11::string::operator+=(local_e8,(char)local_11c);
      iStack_118 = iStack_118 + -0x41;
      local_11c = local_11c + -0x31;
      if ((local_11c == local_124) && (iStack_118 == iStack_120)) {
        local_148 = local_108;
        std::__cxx11::string::string(local_48,"[Invalid] You picked the same square!\n",local_108);
        FUN_0010c1b3(local_48);
        std::__cxx11::string::~string(local_48);
        FUN_00109ad4();
      }
      else {
        local_114[0] = '\0';
        local_114[1] = '\0';
        local_114[2] = '\0';
        local_114[3] = '\0';
        local_114[4] = '\0';
        local_114[5] = '\0';
        local_114[6] = '\0';
        local_114[7] = '\0';
        local_114[8] = '\0';
        local_114[9] = '\0';
        local_114[10] = '\0';
        local_114[0xb] = '\0';
        local_108[0] = (allocator)0x0;
        local_108[1] = (allocator)0x0;
        local_108[2] = (allocator)0x0;
        local_108[3] = (allocator)0x0;
        local_108[4] = (allocator)0x0;
        local_108[5] = (allocator)0x0;
        local_108[6] = (allocator)0x0;
        local_108[7] = (allocator)0x0;
        local_108[8] = (allocator)0x0;
        local_108[9] = (allocator)0x0;
        local_108[10] = (allocator)0x0;
        local_108[0xb] = (allocator)0x0;
        local_108[0xc] = (allocator)0x0;
        local_108[0xd] = (allocator)0x0;
        local_108[0xe] = (allocator)0x0;
        local_108[0xf] = (allocator)0x0;
        local_f8 = 0;
        local_1a3[0] = '\0';
        local_1a3[1] = '\0';
        local_1a3[2] = 0;
        if (local_1a6 != '\x01') {
          uVar5 = FUN_0010cddc(CONCAT44(iStack_120,local_124),CONCAT44(iStack_118,local_11c),
                               local_114,local_108,local_1a3);
          if ((uVar5 & 0xff) == 0) {
            local_140 = &local_1a7;
            std::__cxx11::string::string
                      (local_48,"[Invalid] Piece can not move to that square!\n",&local_1a7);
            FUN_0010c1b3(local_48);
            std::__cxx11::string::~string(local_48);
            FUN_00109ad4();
            goto LAB_0010ef87;
          }
        }
        if (local_1a3[0] == '\x01') {
          std::operator<<((ostream *)std::cout,"Promote to (Q, R, N, B): ");
          std::__cxx11::string::string(local_68);
          std::getline<>((istream *)std::cin,local_68);
          uVar8 = std::__cxx11::string::length();
          if (uVar8 < 2) {
            pcVar7 = (char *)std::__cxx11::string::operator[]((ulong)local_68);
            iVar4 = toupper((int)*pcVar7);
            local_1a4 = (char)iVar4;
            if ((((local_1a4 == 'Q') || (local_1a4 == 'R')) || (local_1a4 == 'N')) ||
               (local_1a4 == 'B')) {
              uVar2 = FUN_0010586a(DAT_00116400,local_124,iStack_120);
              local_1a3[1] = uVar2;
              iVar4 = FUN_00108bb6(DAT_00116400);
              if (iVar4 == 0) {
                iVar4 = toupper((int)local_1a4);
                local_1a3[2] = (char)iVar4;
              }
              else {
                iVar4 = tolower((int)local_1a4);
                local_1a3[2] = (char)iVar4;
              }
              std::__cxx11::string::operator+=(local_e8,'=');
              iVar4 = toupper((int)local_1a4);
              std::__cxx11::string::operator+=(local_e8,(char)iVar4);
              bVar1 = true;
            }
            else {
              local_130 = &local_1a7;
              std::__cxx11::string::string(local_48,"Invalid character.\n",&local_1a7);
              FUN_0010c1b3(local_48);
              std::__cxx11::string::~string(local_48);
              FUN_00109ad4();
              bVar1 = false;
            }
          }
          else {
            local_138 = &local_1a7;
            std::__cxx11::string::string
                      (local_48,"You should type only one character (Q, R, N or B)\n",&local_1a7);
            FUN_0010c1b3(local_48);
            std::__cxx11::string::~string(local_48);
            FUN_00109ad4();
            bVar1 = false;
          }
          std::__cxx11::string::~string(local_68);
          if (!bVar1) goto LAB_0010ef87;
        }
        FUN_00108d28(DAT_00116400,local_e8);
        FUN_0010dcd1(CONCAT44(iStack_120,local_124),CONCAT44(iStack_118,local_11c),local_114,
                     (char *)local_108,local_1a3,local_1a6);
        cVar3 = FUN_0010893a(DAT_00116400,(char *)0x0);
        if (cVar3 == '\x01') {
          iVar4 = FUN_00108bb6(DAT_00116400);
          if (iVar4 == 0) {
            std::operator<<((ostream *)std::cout,"White king is in check! (but who cares)\n");
          }
          else {
            std::operator<<((ostream *)std::cout,"Black king is in check! (but who cares)\n");
          }
        }
        uVar9 = FUN_00108398(DAT_00116400);
        if (((uint)uVar9 & 0xff) == 1) {
          iVar4 = FUN_00108bb6(DAT_00116400);
          if (iVar4 == 0) {
            DAT_00116408 = 1;
          }
          else {
            DAT_00116408 = 1;
            DAT_00116409 = 1;
          }
        }
      }
    }
LAB_0010ef87:
    std::__cxx11::string::~string(local_88);
  }
  else {
    local_168 = local_108;
    std::__cxx11::string::string
              (local_48,"You should type only two characters (column and row)\n",local_108);
    FUN_0010c1b3(local_48);
    std::__cxx11::string::~string(local_48);
    FUN_00109ad4();
  }
  std::__cxx11::string::~string(local_a8);
LAB_0010efa2:
  std::__cxx11::string::~string(local_c8);
  std::__cxx11::string::~string(local_e8);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_0010f302(void)

{
  char cVar1;
  int iVar2;
  char *pcVar3;
  undefined8 uVar4;
  long in_FS_OFFSET;
  char local_d3 [3];
  long local_d0;
  int local_c4;
  int iStack_c0;
  int local_bc;
  int iStack_b8;
  char local_b4 [12];
  undefined1 local_a8 [16];
  undefined4 local_98;
  string local_88 [32];
  string local_68 [32];
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::__cxx11::string::string(local_88);
  local_d0 = FUN_001098ee(DAT_00116400 + 0x40);
  local_b4[0] = '\0';
  local_b4[1] = '\0';
  local_b4[2] = '\0';
  local_b4[3] = '\0';
  local_b4[4] = '\0';
  local_b4[5] = '\0';
  local_b4[6] = '\0';
  local_b4[7] = '\0';
  local_b4[8] = '\0';
  local_b4[9] = '\0';
  local_b4[10] = '\0';
  local_b4[0xb] = '\0';
  local_a8 = (undefined1  [16])0x0;
  local_98 = 0;
  local_d3[0] = '\0';
  local_d3[1] = '\0';
  local_d3[2] = 0;
  std::__cxx11::string::string(local_68,(string *)((local_d0 + 5) * 0x20 + DAT_00116400));
  std::__cxx11::string::string(local_48,(string *)((local_d0 + 0x55) * 0x20 + DAT_00116400));
  pcVar3 = (char *)std::__cxx11::string::operator[]((ulong)local_68);
  iStack_c0 = (int)*pcVar3;
  pcVar3 = (char *)std::__cxx11::string::operator[]((ulong)local_68);
  local_c4 = (int)*pcVar3;
  pcVar3 = (char *)std::__cxx11::string::operator[]((ulong)local_48);
  iStack_b8 = (int)*pcVar3;
  pcVar3 = (char *)std::__cxx11::string::operator[]((ulong)local_48);
  local_bc = (int)*pcVar3;
  iStack_c0 = toupper(iStack_c0);
  cVar1 = FUN_0010586a(DAT_00116400,local_c4 + -0x31,iStack_c0 + -0x41);
  std::__cxx11::string::operator+=(local_88,cVar1);
  std::__cxx11::string::operator+=(local_88,(char)iStack_c0);
  std::__cxx11::string::operator+=(local_88,(char)local_c4);
  std::__cxx11::string::operator+=(local_88,"-");
  iStack_c0 = iStack_c0 + -0x41;
  local_c4 = local_c4 + -0x31;
  iStack_b8 = toupper(iStack_b8);
  std::__cxx11::string::operator+=(local_88,(char)iStack_b8);
  std::__cxx11::string::operator+=(local_88,(char)local_bc);
  iStack_b8 = iStack_b8 + -0x41;
  local_bc = local_bc + -0x31;
  FUN_00108d28(DAT_00116400,local_88);
  FUN_0010dcd1(CONCAT44(iStack_c0,local_c4),CONCAT44(iStack_b8,local_bc),local_b4,local_a8,local_d3,
               '\x01');
  cVar1 = FUN_0010893a(DAT_00116400,(char *)0x0);
  if (cVar1 == '\x01') {
    iVar2 = FUN_00108bb6(DAT_00116400);
    if (iVar2 == 0) {
      std::operator<<((ostream *)std::cout,"White king is in check! (but who cares)\n");
    }
    else {
      std::operator<<((ostream *)std::cout,"Black king is in check! (but who cares)\n");
    }
  }
  uVar4 = FUN_00108398(DAT_00116400);
  if (((uint)uVar4 & 0xff) == 1) {
    iVar2 = FUN_00108bb6(DAT_00116400);
    if (iVar2 == 0) {
      DAT_00116408 = 1;
    }
    else {
      DAT_00116408 = 1;
      DAT_00116409 = 1;
    }
  }
  std::__cxx11::string::~string(local_48);
  std::__cxx11::string::~string(local_68);
  std::__cxx11::string::~string(local_88);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



void FUN_0010f6fb(void)

{
  char cVar1;
  ostream *poVar2;
  char *pcVar3;
  ulong uVar4;
  long in_FS_OFFSET;
  uint local_29c;
  undefined8 local_298;
  time_t local_290;
  string local_288 [32];
  string local_268 [32];
  string local_248 [32];
  ofstream local_228 [520];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::__cxx11::string::string(local_288);
  std::operator<<((ostream *)std::cout,"Type file name to be saved (no extension): ");
  std::getline<>((istream *)std::cin,local_288);
  std::__cxx11::string::operator+=(local_288,".dat");
  std::ofstream::ofstream(local_228,local_288,0x10);
  cVar1 = std::ofstream::is_open();
  if (cVar1 == '\0') {
    std::operator<<((ostream *)std::cout,"Error creating file! Save failed\n");
  }
  else {
    local_298 = std::chrono::_V2::system_clock::now();
    local_290 = FUN_00110b03(&local_298);
    poVar2 = std::operator<<((ostream *)local_228,"[Chess console] Saved at: ");
    pcVar3 = ctime(&local_290);
    std::operator<<(poVar2,pcVar3);
    local_29c = 0;
    while( true ) {
      uVar4 = FUN_001098ee(DAT_00116400 + 0x40);
      if (uVar4 <= local_29c) break;
      FUN_0010991c(DAT_00116400 + 0x40,(ulong)local_29c);
      pcVar3 = (char *)std::__cxx11::string::c_str();
      poVar2 = std::operator<<((ostream *)local_228,pcVar3);
      poVar2 = std::operator<<(poVar2," | ");
      FUN_0010991c(DAT_00116400 + 0x40,(ulong)local_29c);
      pcVar3 = (char *)std::__cxx11::string::c_str();
      poVar2 = std::operator<<(poVar2,pcVar3);
      std::operator<<(poVar2,"\n");
      local_29c = local_29c + 1;
    }
    std::ofstream::close();
    std::operator+(local_268,"Game saved as ");
    FUN_00110bcf(local_248,(char *)local_268);
    FUN_0010c1b3(local_248);
    std::__cxx11::string::~string(local_248);
    std::__cxx11::string::~string(local_268);
  }
  std::ofstream::~ofstream(local_228);
  std::__cxx11::string::~string(local_288);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



// WARNING: Removing unreachable block (ram,0x00110268)

void FUN_0010fa2b(void)

{
  void *pvVar1;
  bool bVar2;
  undefined1 uVar3;
  int iVar4;
  uint uVar5;
  undefined1 *puVar6;
  istream *piVar7;
  long lVar8;
  string *psVar9;
  long in_FS_OFFSET;
  char local_349;
  allocator local_348;
  char local_347 [3];
  int local_344;
  undefined8 local_340;
  allocator *local_330;
  allocator *local_328;
  allocator *local_320;
  int local_314;
  int iStack_310;
  int local_30c;
  int iStack_308;
  char local_304 [12];
  allocator local_2f8 [16];
  undefined4 local_2e8;
  string local_2d8 [32];
  string local_2b8 [32];
  string local_298 [32];
  string local_278 [32];
  string asStack_258 [32];
  ifstream local_238 [256];
  ios aiStack_138 [264];
  long local_30;
  
  local_30 = *(long *)(in_FS_OFFSET + 0x28);
  std::__cxx11::string::string(local_2d8);
  std::operator<<((ostream *)std::cout,"Type file name to be loaded (no extension): ");
  std::getline<>((istream *)std::cin,local_2d8);
  std::__cxx11::string::operator+=(local_2d8,".dat");
  std::ifstream::ifstream(local_238,local_2d8,8);
  bVar2 = std::ios::operator_cast_to_bool(aiStack_138);
  pvVar1 = DAT_00116400;
  if (bVar2) {
    if ((DAT_00116400 != (void *)0x0) && (DAT_00116400 != (void *)0x0)) {
      FUN_00104dea((long)DAT_00116400);
      operator_delete(pvVar1);
    }
    puVar6 = operator_new(0x1038);
    FUN_00103b42(puVar6);
    DAT_00116400 = puVar6;
    std::__cxx11::string::string(local_2b8);
    do {
      do {
        piVar7 = std::getline<>((istream *)local_238,local_2b8);
        bVar2 = std::ios::operator_cast_to_bool
                          ((ios *)(piVar7 + *(long *)(*(long *)piVar7 + -0x18)));
        if (!bVar2) {
          std::operator+(local_298,"Game loaded from ");
          FUN_00110bcf(local_278,(char *)local_298);
          FUN_0010c1b3(local_278);
          std::__cxx11::string::~string(local_278);
          std::__cxx11::string::~string(local_298);
          goto LAB_001101a0;
        }
        iVar4 = std::__cxx11::string::compare((ulong)local_2b8,0,(char *)0x1);
      } while (iVar4 == 0);
      psVar9 = local_278;
      for (lVar8 = 1; -1 < lVar8; lVar8 = lVar8 + -1) {
        std::__cxx11::string::string(psVar9);
        psVar9 = psVar9 + 0x20;
      }
      local_340 = std::__cxx11::string::find((char *)local_2b8,0x1120df);
      std::__cxx11::string::substr((ulong)local_298,(ulong)local_2b8);
      std::__cxx11::string::operator=(local_278,local_298);
      std::__cxx11::string::~string(local_298);
      std::__cxx11::string::find((char *)local_2b8,0x1120e2);
      std::__cxx11::string::substr((ulong)local_298,(ulong)local_2b8);
      std::__cxx11::string::operator=(asStack_258,local_298);
      std::__cxx11::string::~string(local_298);
      local_344 = 0;
      while( true ) {
        if ((local_344 < 2) &&
           (uVar5 = FUN_00110d8d(local_278 + (long)local_344 * 0x20,""), (char)uVar5 != '\0')) {
          bVar2 = true;
        }
        else {
          bVar2 = false;
        }
        puVar6 = DAT_00116400;
        if (!bVar2) {
          bVar2 = true;
          goto LAB_001100ca;
        }
        local_349 = '\0';
        std::__cxx11::string::string(local_298,local_278 + (long)local_344 * 0x20);
        FUN_00108c08(puVar6,(ulong)local_298,&local_314,&local_30c,&local_349);
        std::__cxx11::string::~string(local_298);
        if ((((iStack_310 < 0) || (7 < iStack_310)) || (local_314 < 0)) ||
           (((7 < local_314 || (iStack_308 < 0)) ||
            ((7 < iStack_308 || ((local_30c < 0 || (7 < local_30c)))))))) {
          local_330 = local_2f8;
          std::__cxx11::string::string
                    (local_298,"[Invalid] Can\'t load this game because there are invalid lines!\n",
                     local_2f8);
          FUN_0010c1b3(local_298);
          std::__cxx11::string::~string(local_298);
          FUN_00109ad4();
          puVar6 = operator_new(0x1038);
          FUN_00103b42(puVar6);
          DAT_00116400 = puVar6;
          goto LAB_00110072;
        }
        local_304[0] = '\0';
        local_304[1] = '\0';
        local_304[2] = '\0';
        local_304[3] = '\0';
        local_304[4] = '\0';
        local_304[5] = '\0';
        local_304[6] = '\0';
        local_304[7] = '\0';
        local_304[8] = '\0';
        local_304[9] = '\0';
        local_304[10] = '\0';
        local_304[0xb] = '\0';
        local_2f8[0] = (allocator)0x0;
        local_2f8[1] = (allocator)0x0;
        local_2f8[2] = (allocator)0x0;
        local_2f8[3] = (allocator)0x0;
        local_2f8[4] = (allocator)0x0;
        local_2f8[5] = (allocator)0x0;
        local_2f8[6] = (allocator)0x0;
        local_2f8[7] = (allocator)0x0;
        local_2f8[8] = (allocator)0x0;
        local_2f8[9] = (allocator)0x0;
        local_2f8[10] = (allocator)0x0;
        local_2f8[0xb] = (allocator)0x0;
        local_2f8[0xc] = (allocator)0x0;
        local_2f8[0xd] = (allocator)0x0;
        local_2f8[0xe] = (allocator)0x0;
        local_2f8[0xf] = (allocator)0x0;
        local_2e8 = 0;
        local_347[0] = '\0';
        local_347[1] = '\0';
        local_347[2] = 0;
        uVar5 = FUN_0010cddc(CONCAT44(iStack_310,local_314),CONCAT44(iStack_308,local_30c),local_304
                             ,local_2f8,local_347);
        if ((uVar5 & 0xff) == 0) break;
        if (local_347[0] == '\x01') {
          if ((((local_349 != 'Q') && (local_349 != 'R')) && (local_349 != 'N')) &&
             (local_349 != 'B')) {
            local_320 = &local_348;
            std::__cxx11::string::string
                      (local_298,
                       "[Invalid] Can\'t load this game because there is an invalid promotion!\n",
                       &local_348);
            FUN_0010c1b3(local_298);
            std::__cxx11::string::~string(local_298);
            FUN_00109ad4();
            puVar6 = operator_new(0x1038);
            FUN_00103b42(puVar6);
            DAT_00116400 = puVar6;
            goto LAB_00110072;
          }
          uVar3 = FUN_0010586a((long)DAT_00116400,local_314,iStack_310);
          local_347[1] = uVar3;
          iVar4 = FUN_00108bb6((long)DAT_00116400);
          if (iVar4 == 0) {
            iVar4 = toupper((int)local_349);
            local_347[2] = (char)iVar4;
          }
          else {
            iVar4 = tolower((int)local_349);
            local_347[2] = (char)iVar4;
          }
        }
        FUN_00108d28((long)DAT_00116400,local_278 + (long)local_344 * 0x20);
        FUN_0010dcd1(CONCAT44(iStack_310,local_314),CONCAT44(iStack_308,local_30c),local_304,
                     (char *)local_2f8,local_347,'\0');
        local_344 = local_344 + 1;
      }
      local_328 = &local_348;
      std::__cxx11::string::string
                (local_298,"[Invalid] Can\'t load this game because there are invalid moves!\n",
                 &local_348);
      FUN_0010c1b3(local_298);
      std::__cxx11::string::~string(local_298);
      FUN_00109ad4();
      puVar6 = operator_new(0x1038);
      FUN_00103b42(puVar6);
      DAT_00116400 = puVar6;
LAB_00110072:
      bVar2 = false;
LAB_001100ca:
      psVar9 = (string *)local_238;
      while (psVar9 != local_278) {
        psVar9 = psVar9 + -0x20;
        std::__cxx11::string::~string(psVar9);
      }
    } while (bVar2);
LAB_001101a0:
    std::__cxx11::string::~string(local_2b8);
  }
  else {
    std::operator+(local_298,"Error loading ");
    FUN_00110bcf(local_278,(char *)local_298);
    FUN_0010c1b3(local_278);
    std::__cxx11::string::~string(local_278);
    std::__cxx11::string::~string(local_298);
    puVar6 = operator_new(0x1038);
    FUN_00103b42(puVar6);
    DAT_00116400 = puVar6;
  }
  std::ifstream::~ifstream(local_238);
  std::__cxx11::string::~string(local_2d8);
  if (local_30 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 FUN_001105fc(void)

{
  char cVar1;
  ostream *poVar2;
  long lVar3;
  char *pcVar4;
  ulong uVar5;
  long in_FS_OFFSET;
  allocator local_82;
  char local_81;
  allocator *local_78;
  allocator *local_70;
  string local_68 [32];
  string local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  local_81 = '\x01';
  FUN_0010c205();
  FUN_0010c21f();
  local_78 = &local_82;
  std::__cxx11::string::string(local_68,"",&local_82);
  FUN_00109ad4();
  do {
    while( true ) {
      if (local_81 == '\0') goto LAB_0011099a;
      if (DAT_00116408 != '\0') {
        if (DAT_00116409 == '\x01') {
          poVar2 = std::operator<<((ostream *)std::cout,"\n");
          std::operator<<(poVar2,
                          "Checkmate! White wins the game! (Now you only need to ... It was in every soviet ...!)\n"
                         );
          fflush(stdout);
        }
        else {
          poVar2 = std::operator<<((ostream *)std::cout,"\n");
          std::operator<<(poVar2,"Checkmate! (Maybe...) But black surely wins the game!\n");
          fflush(stdout);
        }
                    // WARNING: Subroutine does not return
        exit(0);
      }
      FUN_0010c5a0();
      FUN_0010c57c();
      std::operator<<((ostream *)std::cout,"Type here: ");
      std::getline<>((istream *)std::cin,local_68);
      lVar3 = std::__cxx11::string::length();
      if (lVar3 == 1) break;
      std::operator<<((ostream *)std::cout,"Invalid option. Type one letter only\n\n");
    }
    pcVar4 = (char *)std::__cxx11::string::operator[]((ulong)local_68);
    if ((int)*pcVar4 - 0x4dU < 0x25) {
      uVar5 = 1L << ((byte)((int)*pcVar4 - 0x4dU) & 0x3f);
      if ((uVar5 & 0x1000000010) == 0) {
        if ((uVar5 & 0x100000001) == 0) {
          if ((uVar5 & 0x200000002) == 0) goto LAB_00110957;
          FUN_0010e04a();
          FUN_0010c205();
          FUN_0010c21f();
          FUN_0010c853(DAT_00116400);
          FUN_0010ccce(DAT_00116400);
        }
        else if (DAT_00116400 == 0) {
          std::operator<<((ostream *)std::cout,"No game running!\n");
        }
        else {
          cVar1 = FUN_00108b9c(DAT_00116400);
          if (cVar1 == '\0') {
            local_70 = &local_82;
            std::__cxx11::string::string(local_48,"",&local_82);
            FUN_0010e25e((ulong)local_48);
            std::__cxx11::string::~string(local_48);
            FUN_00109ad4();
            FUN_0010c205();
            FUN_0010c21f();
            FUN_0010c853(DAT_00116400);
            FUN_0010ccce(DAT_00116400);
            std::operator<<((ostream *)std::cout,"BOT IS THINKING HEAVILY!!!!!!!!!!!");
            fflush(stdout);
            usleep(3000000);
            FUN_0010f302();
            FUN_0010c205();
            FUN_0010c21f();
            FUN_0010c853(DAT_00116400);
            FUN_0010ccce(DAT_00116400);
          }
          else {
            std::operator<<((ostream *)std::cout,"This game has already finished!\n");
          }
        }
      }
      else {
        local_81 = '\0';
      }
    }
    else {
LAB_00110957:
      std::operator<<((ostream *)std::cout,"Option does not exist\n\n");
    }
    cVar1 = FUN_00108b9c(DAT_00116400);
  } while (cVar1 == '\0');
LAB_0011099a:
  std::__cxx11::string::~string(local_68);
  if (local_20 == *(long *)(in_FS_OFFSET + 0x28)) {
    return 0;
  }
                    // WARNING: Subroutine does not return
  __stack_chk_fail();
}



int FUN_00110a8f(void *param_1,void *param_2,size_t param_3)

{
  int iVar1;
  
  if (param_3 == 0) {
    iVar1 = 0;
  }
  else {
    iVar1 = memcmp(param_1,param_2,param_3);
  }
  return iVar1;
}



void FUN_00110acf(char *param_1)

{
  strlen(param_1);
  return;
}



undefined8 FUN_00110aee(undefined8 *param_1)

{
  return *param_1;
}



void FUN_00110b03(undefined8 *param_1)

{
  long in_FS_OFFSET;
  undefined8 local_20;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_20 = FUN_00110b64(param_1);
  local_18 = FUN_00110b79(&local_20);
  FUN_00110b98(&local_18);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return;
}



undefined8 FUN_00110b64(undefined8 *param_1)

{
  return *param_1;
}



void FUN_00110b79(undefined8 *param_1)

{
  FUN_00110eed(param_1);
  return;
}



undefined8 FUN_00110b98(undefined8 *param_1)

{
  return *param_1;
}



void FUN_00110bae(undefined8 *param_1,undefined8 *param_2)

{
  *param_1 = *param_2;
  return;
}



string * FUN_00110bcf(string *param_1,char *param_2)

{
  undefined8 uVar1;
  string *psVar2;
  
  uVar1 = std::__cxx11::string::append(param_2);
  psVar2 = (string *)FUN_00110edb(uVar1);
  std::__cxx11::string::string(param_1,psVar2);
  return param_1;
}



undefined8 FUN_00110c1a(void)

{
  int iVar1;
  long lVar2;
  long lVar3;
  size_t sVar4;
  void *pvVar5;
  void *pvVar6;
  
  lVar2 = std::__cxx11::string::size();
  lVar3 = std::__cxx11::string::size();
  if (lVar2 == lVar3) {
    sVar4 = std::__cxx11::string::size();
    pvVar5 = (void *)std::__cxx11::string::data();
    pvVar6 = (void *)std::__cxx11::string::data();
    iVar1 = FUN_00110a8f(pvVar6,pvVar5,sVar4);
    if (iVar1 == 0) {
      return 1;
    }
  }
  return 0;
}



// WARNING: Unknown calling convention: __cdecl -- yet parameter storage is locked
// std::__cxx11::string std::TEMPNAMEPLACEHOLDERVALUE(char const*, std::__cxx11::string const&)

string * __cdecl std::operator+(string *param_1,char *param_2)

{
  undefined8 uVar1;
  ulong uVar2;
  undefined8 uVar3;
  long in_FS_OFFSET;
  undefined1 local_21;
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::__cxx11::string::get_allocator();
  uVar1 = std::__cxx11::string::size();
  uVar2 = std::__cxx11::string::c_str();
  uVar3 = FUN_00110acf(param_2);
  FUN_00110db9(param_1,(ulong)param_2,uVar3,uVar2,uVar1,&local_21);
  FUN_00109ad4();
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return param_1;
}



uint FUN_00110d8d(undefined8 param_1,char *param_2)

{
  undefined8 uVar1;
  
  uVar1 = FUN_00110f6d(param_1,param_2);
  return (uint)uVar1 ^ 1;
}



string * FUN_00110db9(string *param_1,ulong param_2,undefined8 param_3,ulong param_4,
                     undefined8 param_5,undefined8 param_6)

{
  long in_FS_OFFSET;
  allocator local_51;
  undefined8 local_50;
  undefined8 local_48;
  allocator *local_40;
  undefined8 local_38;
  allocator *local_30;
  undefined8 local_28;
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  local_40 = &local_51;
  local_50 = param_6;
  local_48 = param_6;
  local_38 = param_6;
  local_30 = local_40;
  local_28 = param_6;
  std::__cxx11::string::string(param_1,&local_51);
  FUN_00109ad4();
  std::__cxx11::string::reserve((ulong)param_1);
  std::__cxx11::string::append((char *)param_1,param_2);
  std::__cxx11::string::append((char *)param_1,param_4);
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return param_1;
}



undefined8 FUN_00110edb(undefined8 param_1)

{
  return param_1;
}



undefined8 FUN_00110eed(undefined8 *param_1)

{
  long in_FS_OFFSET;
  long local_20;
  undefined8 local_18;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_20 = FUN_00110aee(param_1);
  local_20 = local_20 / 1000000000;
  FUN_00110bae(&local_18,&local_20);
  if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) {
                    // WARNING: Subroutine does not return
    __stack_chk_fail();
  }
  return local_18;
}



undefined8 FUN_00110f6d(undefined8 param_1,char *param_2)

{
  int iVar1;
  long lVar2;
  long lVar3;
  size_t sVar4;
  void *pvVar5;
  
  lVar2 = std::__cxx11::string::size();
  lVar3 = FUN_00110acf(param_2);
  if (lVar2 == lVar3) {
    sVar4 = std::__cxx11::string::size();
    pvVar5 = (void *)std::__cxx11::string::data();
    iVar1 = FUN_00110a8f(pvVar5,param_2,sVar4);
    if (iVar1 == 0) {
      return 1;
    }
  }
  return 0;
}



void _DT_FINI(void)

{
  return;
}


