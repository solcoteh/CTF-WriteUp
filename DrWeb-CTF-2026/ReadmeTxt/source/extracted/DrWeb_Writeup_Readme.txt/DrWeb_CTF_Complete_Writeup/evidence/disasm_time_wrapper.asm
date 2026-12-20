
/mnt/data/drweb_staging/artifacts/encrypted/Crypt.exe:     file format pei-i386


Disassembly of section .text:

00412d9c <.text+0x11d9c>:
  412d9c:	8b ff                	mov    edi,edi
  412d9e:	55                   	push   ebp
  412d9f:	8b ec                	mov    ebp,esp
  412da1:	51                   	push   ecx
  412da2:	51                   	push   ecx
  412da3:	83 65 f8 00          	and    DWORD PTR [ebp-0x8],0x0
  412da7:	8d 45 f8             	lea    eax,[ebp-0x8]
  412daa:	83 65 fc 00          	and    DWORD PTR [ebp-0x4],0x0
  412dae:	50                   	push   eax
  412daf:	ff 15 80 70 42 00    	call   DWORD PTR ds:0x427080
  412db5:	8b 45 f8             	mov    eax,DWORD PTR [ebp-0x8]
  412db8:	8b 4d fc             	mov    ecx,DWORD PTR [ebp-0x4]
  412dbb:	2d 00 80 3e d5       	sub    eax,0xd53e8000
  412dc0:	81 d9 de b1 9d 01    	sbb    ecx,0x19db1de
  412dc6:	81 f9 78 f0 83 04    	cmp    ecx,0x483f078
  412dcc:	7f 19                	jg     0x412de7
  412dce:	7c 07                	jl     0x412dd7
  412dd0:	3d 00 80 47 dd       	cmp    eax,0xdd478000
  412dd5:	73 10                	jae    0x412de7
  412dd7:	6a 00                	push   0x0
  412dd9:	68 80 96 98 00       	push   0x989680
  412dde:	51                   	push   ecx
  412ddf:	50                   	push   eax
  412de0:	e8 9b 29 01 00       	call   0x425780
  412de5:	eb 05                	jmp    0x412dec
  412de7:	83 c8 ff             	or     eax,0xffffffff
  412dea:	8b d0                	mov    edx,eax
  412dec:	8b 4d 08             	mov    ecx,DWORD PTR [ebp+0x8]
  412def:	85 c9                	test   ecx,ecx
  412df1:	74 05                	je     0x412df8
  412df3:	89 01                	mov    DWORD PTR [ecx],eax
  412df5:	89 51 04             	mov    DWORD PTR [ecx+0x4],edx
  412df8:	c9                   	leave
  412df9:	c3                   	ret
  412dfa:	8b ff                	mov    edi,edi
  412dfc:	55                   	push   ebp
  412dfd:	8b ec                	mov    ebp,esp
  412dff:	51                   	push   ecx
  412e00:	ff 75 08             	push   DWORD PTR [ebp+0x8]
  412e03:	c7 45 fc 00 00 00 00 	mov    DWORD PTR [ebp-0x4],0x0
  412e0a:	8b 45 fc             	mov    eax,DWORD PTR [ebp-0x4]
  412e0d:	e8 2f 65 00 00       	call   0x419341
  412e12:	59                   	pop    ecx
  412e13:	c9                   	leave
  412e14:	c3                   	ret
  412e15:	8b ff                	mov    edi,edi
  412e17:	55                   	push   ebp
  412e18:	8b ec                	mov    ebp,esp
  412e1a:	53                   	push   ebx
  412e1b:	56                   	push   esi
  412e1c:	8b 75 0c             	mov    esi,DWORD PTR [ebp+0xc]
  412e1f:	57                   	push   edi
