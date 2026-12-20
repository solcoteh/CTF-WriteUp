
/mnt/data/drweb_staging/artifacts/encrypted/Crypt.exe:     file format pei-i386


Disassembly of section .text:

004121c6 <.text+0x111c6>:
  4121c6:	e8 be 63 00 00       	call   0x418589
  4121cb:	69 48 18 fd 43 03 00 	imul   ecx,DWORD PTR [eax+0x18],0x343fd
  4121d2:	81 c1 c3 9e 26 00    	add    ecx,0x269ec3
  4121d8:	89 48 18             	mov    DWORD PTR [eax+0x18],ecx
  4121db:	c1 e9 10             	shr    ecx,0x10
  4121de:	81 e1 ff 7f 00 00    	and    ecx,0x7fff
  4121e4:	8b c1                	mov    eax,ecx
  4121e6:	c3                   	ret
  4121e7:	8b ff                	mov    edi,edi
  4121e9:	55                   	push   ebp
  4121ea:	8b ec                	mov    ebp,esp
  4121ec:	e8 98 63 00 00       	call   0x418589
  4121f1:	8b 4d 08             	mov    ecx,DWORD PTR [ebp+0x8]
  4121f4:	89 48 18             	mov    DWORD PTR [eax+0x18],ecx
  4121f7:	5d                   	pop    ebp
  4121f8:	c3                   	ret
  4121f9:	6a 08                	push   0x8
  4121fb:	68 e8 31 43 00       	push   0x4331e8
  412200:	e8 6b ca ff ff       	call   0x40ec70
  412205:	8b 45 08             	mov    eax,DWORD PTR [ebp+0x8]
  412208:	ff 30                	push   DWORD PTR [eax]
  41220a:	e8 db 06 00 00       	call   0x4128ea
  41220f:	59                   	pop    ecx
  412210:	83 65 fc 00          	and    DWORD PTR [ebp-0x4],0x0
  412214:	8b 75 0c             	mov    esi,DWORD PTR [ebp+0xc]
  412217:	ff 76 04             	push   DWORD PTR [esi+0x4]
  41221a:	8b 06                	mov    eax,DWORD PTR [esi]
  41221c:	ff 30                	push   DWORD PTR [eax]
  41221e:	e8                   	.byte 0xe8
  41221f:	bb                   	.byte 0xbb
