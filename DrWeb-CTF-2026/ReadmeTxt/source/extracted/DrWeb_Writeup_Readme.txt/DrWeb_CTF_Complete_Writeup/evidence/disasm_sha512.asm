
/mnt/data/drweb_staging/artifacts/encrypted/Crypt.exe:     file format pei-i386


Disassembly of section .text:

0040c520 <.text+0xb520>:
  40c520:	b8 dc 00 00 00       	mov    eax,0xdc
  40c525:	e8 46 20 00 00       	call   0x40e570
  40c52a:	a1 54 40 43 00       	mov    eax,ds:0x434054
  40c52f:	33 c4                	xor    eax,esp
  40c531:	89 84 24 d8 00 00 00 	mov    DWORD PTR [esp+0xd8],eax
  40c538:	8b 84 24 e8 00 00 00 	mov    eax,DWORD PTR [esp+0xe8]
  40c53f:	0f 57 c0             	xorps  xmm0,xmm0
  40c542:	8b 8c 24 e0 00 00 00 	mov    ecx,DWORD PTR [esp+0xe0]
  40c549:	85 c0                	test   eax,eax
  40c54b:	56                   	push   esi
  40c54c:	ff b4 24 e8 00 00 00 	push   DWORD PTR [esp+0xe8]
  40c553:	be 80 4f 43 00       	mov    esi,0x434f80
  40c558:	c7 44 24 08 08 c9 bc 	mov    DWORD PTR [esp+0x8],0xf3bcc908
  40c55f:	f3 
  40c560:	0f 45 f0             	cmovne esi,eax
  40c563:	c7 44 24 0c 67 e6 09 	mov    DWORD PTR [esp+0xc],0x6a09e667
  40c56a:	6a 
  40c56b:	51                   	push   ecx
  40c56c:	8d 44 24 0c          	lea    eax,[esp+0xc]
  40c570:	c7 44 24 14 3b a7 ca 	mov    DWORD PTR [esp+0x14],0x84caa73b
  40c577:	84 
  40c578:	50                   	push   eax
  40c579:	c7 44 24 1c 85 ae 67 	mov    DWORD PTR [esp+0x1c],0xbb67ae85
  40c580:	bb 
  40c581:	c7 44 24 20 2b f8 94 	mov    DWORD PTR [esp+0x20],0xfe94f82b
  40c588:	fe 
  40c589:	c7 44 24 24 72 f3 6e 	mov    DWORD PTR [esp+0x24],0x3c6ef372
  40c590:	3c 
  40c591:	c7 44 24 28 f1 36 1d 	mov    DWORD PTR [esp+0x28],0x5f1d36f1
  40c598:	5f 
  40c599:	c7 44 24 2c 3a f5 4f 	mov    DWORD PTR [esp+0x2c],0xa54ff53a
  40c5a0:	a5 
  40c5a1:	c7 44 24 30 d1 82 e6 	mov    DWORD PTR [esp+0x30],0xade682d1
  40c5a8:	ad 
  40c5a9:	c7 44 24 34 7f 52 0e 	mov    DWORD PTR [esp+0x34],0x510e527f
  40c5b0:	51 
  40c5b1:	c7 44 24 38 1f 6c 3e 	mov    DWORD PTR [esp+0x38],0x2b3e6c1f
  40c5b8:	2b 
  40c5b9:	c7 44 24 3c 8c 68 05 	mov    DWORD PTR [esp+0x3c],0x9b05688c
  40c5c0:	9b 
  40c5c1:	c7 44 24 40 6b bd 41 	mov    DWORD PTR [esp+0x40],0xfb41bd6b
  40c5c8:	fb 
  40c5c9:	c7 44 24 44 ab d9 83 	mov    DWORD PTR [esp+0x44],0x1f83d9ab
  40c5d0:	1f 
  40c5d1:	c7 44 24 48 79 21 7e 	mov    DWORD PTR [esp+0x48],0x137e2179
  40c5d8:	13 
  40c5d9:	c7 44 24 4c 19 cd e0 	mov    DWORD PTR [esp+0x4c],0x5be0cd19
  40c5e0:	5b 
  40c5e1:	66 0f 13 44 24 50    	movlpd QWORD PTR [esp+0x50],xmm0
  40c5e7:	66 0f 13 44 24 58    	movlpd QWORD PTR [esp+0x58],xmm0
  40c5ed:	c7 84 24 e0 00 00 00 	mov    DWORD PTR [esp+0xe0],0x0
  40c5f4:	00 00 00 00 
  40c5f8:	c7 84 24 e4 00 00 00 	mov    DWORD PTR [esp+0xe4],0x40
  40c5ff:	40 00 00 00 
  40c603:	e8 68 07 00 00       	call   0x40cd70
  40c608:	8d 44 24 10          	lea    eax,[esp+0x10]
  40c60c:	50                   	push   eax
  40c60d:	56                   	push   esi
  40c60e:	e8 2d 00 00 00       	call   0x40c640
  40c613:	8d 44 24 18          	lea    eax,[esp+0x18]
  40c617:	68 d8 00 00 00       	push   0xd8
  40c61c:	50                   	push   eax
  40c61d:	e8 fe 4c ff ff       	call   0x401320
  40c622:	8b 8c 24 f8 00 00 00 	mov    ecx,DWORD PTR [esp+0xf8]
  40c629:	83 c4 1c             	add    esp,0x1c
  40c62c:	8b c6                	mov    eax,esi
  40c62e:	5e                   	pop    esi
  40c62f:	33 cc                	xor    ecx,esp
  40c631:	e8 47 1a 00 00       	call   0x40e07d
  40c636:	81 c4 dc 00 00 00    	add    esp,0xdc
  40c63c:	c3                   	ret
  40c63d:	cc                   	int3
  40c63e:	cc                   	int3
  40c63f:	cc                   	int3
