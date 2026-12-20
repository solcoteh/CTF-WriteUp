
/mnt/data/drweb_staging/artifacts/encrypted/Crypt.exe:     file format pei-i386


Disassembly of section .text:

0040c140 <.text+0xb140>:
  40c140:	55                   	push   ebp
  40c141:	8b ec                	mov    ebp,esp
  40c143:	81 ec 10 02 00 00    	sub    esp,0x210
  40c149:	a1 54 40 43 00       	mov    eax,ds:0x434054
  40c14e:	33 c5                	xor    eax,ebp
  40c150:	89 45 f8             	mov    DWORD PTR [ebp-0x8],eax
  40c153:	0f 10 02             	movups xmm0,XMMWORD PTR [edx]
  40c156:	56                   	push   esi
  40c157:	0f 10 4a 10          	movups xmm1,XMMWORD PTR [edx+0x10]
  40c15b:	8b 55 08             	mov    edx,DWORD PTR [ebp+0x8]
  40c15e:	8b f1                	mov    esi,ecx
  40c160:	66 0f 7e c0          	movd   eax,xmm0
  40c164:	8d 8d 94 fe ff ff    	lea    ecx,[ebp-0x16c]
  40c16a:	0f 11 4d e8          	movups XMMWORD PTR [ebp-0x18],xmm1
  40c16e:	24 f8                	and    al,0xf8
  40c170:	66 0f 73 d9 0f       	psrldq xmm1,0xf
  40c175:	0f 11 45 d8          	movups XMMWORD PTR [ebp-0x28],xmm0
  40c179:	88 45 d8             	mov    BYTE PTR [ebp-0x28],al
  40c17c:	66 0f 7e c8          	movd   eax,xmm1
  40c180:	24 3f                	and    al,0x3f
  40c182:	0c 40                	or     al,0x40
  40c184:	88 45 f7             	mov    BYTE PTR [ebp-0x9],al
  40c187:	e8 84 d5 ff ff       	call   0x409710
  40c18c:	8d 85 94 fe ff ff    	lea    eax,[ebp-0x16c]
  40c192:	50                   	push   eax
  40c193:	8d 45 d8             	lea    eax,[ebp-0x28]
  40c196:	50                   	push   eax
  40c197:	8d 95 7c ff ff ff    	lea    edx,[ebp-0x84]
  40c19d:	8d 8d f4 fd ff ff    	lea    ecx,[ebp-0x20c]
  40c1a3:	e8 e8 e7 ff ff       	call   0x40a990
  40c1a8:	8d 95 7c ff ff ff    	lea    edx,[ebp-0x84]
  40c1ae:	8d 8d 44 fe ff ff    	lea    ecx,[ebp-0x1bc]
  40c1b4:	e8 57 eb ff ff       	call   0x40ad10
  40c1b9:	8d 85 44 fe ff ff    	lea    eax,[ebp-0x1bc]
  40c1bf:	50                   	push   eax
  40c1c0:	8d 95 f4 fd ff ff    	lea    edx,[ebp-0x20c]
  40c1c6:	8d 8d e4 fe ff ff    	lea    ecx,[ebp-0x11c]
  40c1cc:	e8 ff ca ff ff       	call   0x408cd0
  40c1d1:	83 c4 0c             	add    esp,0xc
  40c1d4:	8d 8d e4 fe ff ff    	lea    ecx,[ebp-0x11c]
  40c1da:	e8 c1 cf ff ff       	call   0x4091a0
  40c1df:	8d 8d e4 fe ff ff    	lea    ecx,[ebp-0x11c]
  40c1e5:	e8 96 d0 ff ff       	call   0x409280
  40c1ea:	0f 10 85 e4 fe ff ff 	movups xmm0,XMMWORD PTR [ebp-0x11c]
  40c1f1:	8d 95 7c ff ff ff    	lea    edx,[ebp-0x84]
  40c1f7:	8b ce                	mov    ecx,esi
  40c1f9:	0f 11 85 7c ff ff ff 	movups XMMWORD PTR [ebp-0x84],xmm0
  40c200:	0f 10 85 f4 fe ff ff 	movups xmm0,XMMWORD PTR [ebp-0x10c]
  40c207:	0f 11 45 8c          	movups XMMWORD PTR [ebp-0x74],xmm0
  40c20b:	0f 10 85 04 ff ff ff 	movups xmm0,XMMWORD PTR [ebp-0xfc]
  40c212:	0f 11 45 9c          	movups XMMWORD PTR [ebp-0x64],xmm0
  40c216:	0f 10 85 14 ff ff ff 	movups xmm0,XMMWORD PTR [ebp-0xec]
  40c21d:	0f 11 45 ac          	movups XMMWORD PTR [ebp-0x54],xmm0
  40c221:	0f 10 85 24 ff ff ff 	movups xmm0,XMMWORD PTR [ebp-0xdc]
  40c228:	0f 11 45 bc          	movups XMMWORD PTR [ebp-0x44],xmm0
  40c22c:	e8 df d7 ff ff       	call   0x409a10
  40c231:	8b 4d f8             	mov    ecx,DWORD PTR [ebp-0x8]
  40c234:	33 c0                	xor    eax,eax
  40c236:	33 cd                	xor    ecx,ebp
  40c238:	5e                   	pop    esi
  40c239:	e8 3f 1e 00 00       	call   0x40e07d
  40c23e:	8b e5                	mov    esp,ebp
  40c240:	5d                   	pop    ebp
  40c241:	c3                   	ret
  40c242:	cc                   	int3
  40c243:	cc                   	int3
  40c244:	cc                   	int3
  40c245:	cc                   	int3
  40c246:	cc                   	int3
  40c247:	cc                   	int3
  40c248:	cc                   	int3
  40c249:	cc                   	int3
  40c24a:	cc                   	int3
  40c24b:	cc                   	int3
  40c24c:	cc                   	int3
  40c24d:	cc                   	int3
  40c24e:	cc                   	int3
  40c24f:	cc                   	int3
