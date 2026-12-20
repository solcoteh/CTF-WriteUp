
/mnt/data/drweb_staging/artifacts/encrypted/Crypt.exe:     file format pei-i386


Disassembly of section .text:

0040ce50 <.text+0xbe50>:
  40ce50:	b8 60 00 00 00       	mov    eax,0x60
  40ce55:	e8 16 17 00 00       	call   0x40e570
  40ce5a:	a1 54 40 43 00       	mov    eax,ds:0x434054
  40ce5f:	33 c4                	xor    eax,esp
  40ce61:	89 44 24 5c          	mov    DWORD PTR [esp+0x5c],eax
  40ce65:	8b 44 24 6c          	mov    eax,DWORD PTR [esp+0x6c]
  40ce69:	85 c0                	test   eax,eax
  40ce6b:	56                   	push   esi
  40ce6c:	be c0 4f 43 00       	mov    esi,0x434fc0
  40ce71:	0f 45 f0             	cmovne esi,eax
  40ce74:	8d 44 24 04          	lea    eax,[esp+0x4]
  40ce78:	57                   	push   edi
  40ce79:	8b 7c 24 6c          	mov    edi,DWORD PTR [esp+0x6c]
  40ce7d:	50                   	push   eax
  40ce7e:	e8 7d 01 00 00       	call   0x40d000
  40ce83:	83 c4 04             	add    esp,0x4
  40ce86:	85 c0                	test   eax,eax
  40ce88:	75 11                	jne    0x40ce9b
  40ce8a:	5f                   	pop    edi
  40ce8b:	5e                   	pop    esi
  40ce8c:	8b 4c 24 5c          	mov    ecx,DWORD PTR [esp+0x5c]
  40ce90:	33 cc                	xor    ecx,esp
  40ce92:	e8 e6 11 00 00       	call   0x40e07d
  40ce97:	83 c4 60             	add    esp,0x60
  40ce9a:	c3                   	ret
  40ce9b:	ff 74 24 70          	push   DWORD PTR [esp+0x70]
  40ce9f:	8d 44 24 0c          	lea    eax,[esp+0xc]
  40cea3:	57                   	push   edi
  40cea4:	50                   	push   eax
  40cea5:	e8 96 01 00 00       	call   0x40d040
  40ceaa:	8d 44 24 14          	lea    eax,[esp+0x14]
  40ceae:	50                   	push   eax
  40ceaf:	56                   	push   esi
  40ceb0:	e8 2b 00 00 00       	call   0x40cee0
  40ceb5:	8d 44 24 1c          	lea    eax,[esp+0x1c]
  40ceb9:	6a 5c                	push   0x5c
  40cebb:	50                   	push   eax
  40cebc:	e8 5f 44 ff ff       	call   0x401320
  40cec1:	8b 8c 24 80 00 00 00 	mov    ecx,DWORD PTR [esp+0x80]
  40cec8:	83 c4 1c             	add    esp,0x1c
  40cecb:	8b c6                	mov    eax,esi
  40cecd:	5f                   	pop    edi
  40cece:	5e                   	pop    esi
  40cecf:	33 cc                	xor    ecx,esp
  40ced1:	e8 a7 11 00 00       	call   0x40e07d
  40ced6:	83 c4 60             	add    esp,0x60
  40ced9:	c3                   	ret
  40ceda:	cc                   	int3
  40cedb:	cc                   	int3
  40cedc:	cc                   	int3
  40cedd:	cc                   	int3
  40cede:	cc                   	int3
  40cedf:	cc                   	int3
  40cee0:	53                   	push   ebx
  40cee1:	8b 5c 24 0c          	mov    ebx,DWORD PTR [esp+0xc]
  40cee5:	56                   	push   esi
  40cee6:	57                   	push   edi
  40cee7:	8d 7b 18             	lea    edi,[ebx+0x18]
  40ceea:	8b 73 58             	mov    esi,DWORD PTR [ebx+0x58]
  40ceed:	c6 04 3e 80          	mov    BYTE PTR [esi+edi*1],0x80
  40cef1:	46                   	inc    esi
  40cef2:	83 fe 38             	cmp    esi,0x38
  40cef5:	76 21                	jbe    0x40cf18
  40cef7:	b8 40 00 00 00       	mov    eax,0x40
  40cefc:	2b c6                	sub    eax,esi
  40cefe:	50                   	push   eax
  40ceff:	8d 04 3e             	lea    eax,[esi+edi*1]
  40cf02:	6a 00                	push   0x0
  40cf04:	50                   	push   eax
  40cf05:	e8 26 2b 00 00       	call   0x40fa30
  40cf0a:	6a 01                	push   0x1
  40cf0c:	57                   	push   edi
  40cf0d:	53                   	push   ebx
  40cf0e:	33 f6                	xor    esi,esi
  40cf10:	e8 6b 70 ff ff       	call   0x403f80
  40cf15:	83 c4 18             	add    esp,0x18
  40cf18:	b8 38 00 00 00       	mov    eax,0x38
  40cf1d:	2b c6                	sub    eax,esi
  40cf1f:	50                   	push   eax
  40cf20:	8d 04 3e             	lea    eax,[esi+edi*1]
  40cf23:	6a 00                	push   0x0
  40cf25:	50                   	push   eax
  40cf26:	e8 05 2b 00 00       	call   0x40fa30
  40cf2b:	0f b6 43 10          	movzx  eax,BYTE PTR [ebx+0x10]
  40cf2f:	88 47 38             	mov    BYTE PTR [edi+0x38],al
  40cf32:	0f b6 43 11          	movzx  eax,BYTE PTR [ebx+0x11]
  40cf36:	88 47 39             	mov    BYTE PTR [edi+0x39],al
  40cf39:	0f b6 43 12          	movzx  eax,BYTE PTR [ebx+0x12]
  40cf3d:	88 47 3a             	mov    BYTE PTR [edi+0x3a],al
  40cf40:	0f b6 43 13          	movzx  eax,BYTE PTR [ebx+0x13]
  40cf44:	88 47 3b             	mov    BYTE PTR [edi+0x3b],al
  40cf47:	0f b6 43 14          	movzx  eax,BYTE PTR [ebx+0x14]
  40cf4b:	88 47 3c             	mov    BYTE PTR [edi+0x3c],al
  40cf4e:	0f b6 43 15          	movzx  eax,BYTE PTR [ebx+0x15]
  40cf52:	88 47 3d             	mov    BYTE PTR [edi+0x3d],al
  40cf55:	0f b6 43 16          	movzx  eax,BYTE PTR [ebx+0x16]
  40cf59:	6a 01                	push   0x1
  40cf5b:	88 47 3e             	mov    BYTE PTR [edi+0x3e],al
  40cf5e:	0f b6 43 17          	movzx  eax,BYTE PTR [ebx+0x17]
  40cf62:	57                   	push   edi
  40cf63:	53                   	push   ebx
  40cf64:	88 47 3f             	mov    BYTE PTR [edi+0x3f],al
  40cf67:	e8 14 70 ff ff       	call   0x403f80
  40cf6c:	6a 40                	push   0x40
  40cf6e:	57                   	push   edi
  40cf6f:	c7 43 58 00 00 00 00 	mov    DWORD PTR [ebx+0x58],0x0
  40cf76:	e8 a5 43 ff ff       	call   0x401320
  40cf7b:	8b 0b                	mov    ecx,DWORD PTR [ebx]
  40cf7d:	83 c4 20             	add    esp,0x20
  40cf80:	8b 54 24 10          	mov    edx,DWORD PTR [esp+0x10]
  40cf84:	8b c1                	mov    eax,ecx
  40cf86:	c1 e8 08             	shr    eax,0x8
  40cf89:	5f                   	pop    edi
  40cf8a:	88 0a                	mov    BYTE PTR [edx],cl
  40cf8c:	88 42 01             	mov    BYTE PTR [edx+0x1],al
  40cf8f:	8b c1                	mov    eax,ecx
  40cf91:	c1 e8 10             	shr    eax,0x10
  40cf94:	88 42 02             	mov    BYTE PTR [edx+0x2],al
  40cf97:	c1 e9 18             	shr    ecx,0x18
  40cf9a:	88 4a 03             	mov    BYTE PTR [edx+0x3],cl
  40cf9d:	8b 4b 04             	mov    ecx,DWORD PTR [ebx+0x4]
  40cfa0:	8b c1                	mov    eax,ecx
  40cfa2:	c1 e8 08             	shr    eax,0x8
  40cfa5:	88 42 05             	mov    BYTE PTR [edx+0x5],al
  40cfa8:	8b c1                	mov    eax,ecx
  40cfaa:	c1 e8 10             	shr    eax,0x10
  40cfad:	88 42 06             	mov    BYTE PTR [edx+0x6],al
  40cfb0:	88 4a 04             	mov    BYTE PTR [edx+0x4],cl
  40cfb3:	c1 e9 18             	shr    ecx,0x18
  40cfb6:	88 4a 07             	mov    BYTE PTR [edx+0x7],cl
  40cfb9:	8b 4b 08             	mov    ecx,DWORD PTR [ebx+0x8]
  40cfbc:	8b c1                	mov    eax,ecx
  40cfbe:	c1 e8 08             	shr    eax,0x8
  40cfc1:	88 42 09             	mov    BYTE PTR [edx+0x9],al
  40cfc4:	8b c1                	mov    eax,ecx
  40cfc6:	c1 e8 10             	shr    eax,0x10
  40cfc9:	88 4a 08             	mov    BYTE PTR [edx+0x8],cl
  40cfcc:	88 42 0a             	mov    BYTE PTR [edx+0xa],al
  40cfcf:	c1 e9 18             	shr    ecx,0x18
  40cfd2:	88 4a 0b             	mov    BYTE PTR [edx+0xb],cl
  40cfd5:	8b 4b 0c             	mov    ecx,DWORD PTR [ebx+0xc]
  40cfd8:	8b c1                	mov    eax,ecx
  40cfda:	c1 e8 08             	shr    eax,0x8
  40cfdd:	88 42 0d             	mov    BYTE PTR [edx+0xd],al
  40cfe0:	8b c1                	mov    eax,ecx
  40cfe2:	c1 e8 10             	shr    eax,0x10
  40cfe5:	88 4a 0c             	mov    BYTE PTR [edx+0xc],cl
  40cfe8:	c1 e9 18             	shr    ecx,0x18
  40cfeb:	5e                   	pop    esi
  40cfec:	88 42 0e             	mov    BYTE PTR [edx+0xe],al
  40cfef:	b8 01 00 00 00       	mov    eax,0x1
  40cff4:	88 4a 0f             	mov    BYTE PTR [edx+0xf],cl
  40cff7:	5b                   	pop    ebx
  40cff8:	c3                   	ret
  40cff9:	cc                   	int3
  40cffa:	cc                   	int3
  40cffb:	cc                   	int3
  40cffc:	cc                   	int3
  40cffd:	cc                   	int3
  40cffe:	cc                   	int3
  40cfff:	cc                   	int3
  40d000:	56                   	push   esi
  40d001:	8b 74 24 08          	mov    esi,DWORD PTR [esp+0x8]
  40d005:	6a 4c                	push   0x4c
  40d007:	6a 00                	push   0x0
  40d009:	8d 46 10             	lea    eax,[esi+0x10]
  40d00c:	50                   	push   eax
  40d00d:	e8 1e 2a 00 00       	call   0x40fa30
  40d012:	83 c4 0c             	add    esp,0xc
  40d015:	c7 06 01 23 45 67    	mov    DWORD PTR [esi],0x67452301
  40d01b:	c7 46 04 89 ab cd ef 	mov    DWORD PTR [esi+0x4],0xefcdab89
  40d022:	b8 01 00 00 00       	mov    eax,0x1
  40d027:	c7 46 08 fe dc ba 98 	mov    DWORD PTR [esi+0x8],0x98badcfe
  40d02e:	c7 46 0c 76 54 32 10 	mov    DWORD PTR [esi+0xc],0x10325476
  40d035:	5e                   	pop    esi
  40d036:	c3                   	ret
  40d037:	cc                   	int3
  40d038:	cc                   	int3
  40d039:	cc                   	int3
  40d03a:	cc                   	int3
  40d03b:	cc                   	int3
  40d03c:	cc                   	int3
  40d03d:	cc                   	int3
  40d03e:	cc                   	int3
  40d03f:	cc                   	int3
  40d040:	53                   	push   ebx
  40d041:	8b 5c 24 08          	mov    ebx,DWORD PTR [esp+0x8]
  40d045:	55                   	push   ebp
  40d046:	8b 6c 24 10          	mov    ebp,DWORD PTR [esp+0x10]
  40d04a:	56                   	push   esi
  40d04b:	57                   	push   edi
  40d04c:	8b 7c 24 1c          	mov    edi,DWORD PTR [esp+0x1c]
  40d050:	85 ff                	test   edi,edi
  40d052:	0f 84 b6 00 00 00    	je     0x40d10e
  40d058:	8b 43 10             	mov    eax,DWORD PTR [ebx+0x10]
  40d05b:	8b 4b 14             	mov    ecx,DWORD PTR [ebx+0x14]
  40d05e:	8d 14 f8             	lea    edx,[eax+edi*8]
  40d061:	3b d0                	cmp    edx,eax
  40d063:	73 01                	jae    0x40d066
  40d065:	41                   	inc    ecx
  40d066:	8b c7                	mov    eax,edi
  40d068:	89 53 10             	mov    DWORD PTR [ebx+0x10],edx
  40d06b:	c1 e8 1d             	shr    eax,0x1d
  40d06e:	03 c1                	add    eax,ecx
  40d070:	8b 4b 58             	mov    ecx,DWORD PTR [ebx+0x58]
  40d073:	89 43 14             	mov    DWORD PTR [ebx+0x14],eax
  40d076:	85 c9                	test   ecx,ecx
  40d078:	74 64                	je     0x40d0de
  40d07a:	8d 53 18             	lea    edx,[ebx+0x18]
  40d07d:	83 ff 40             	cmp    edi,0x40
  40d080:	73 23                	jae    0x40d0a5
  40d082:	8d 04 39             	lea    eax,[ecx+edi*1]
  40d085:	83 f8 40             	cmp    eax,0x40
  40d088:	73 1b                	jae    0x40d0a5
  40d08a:	57                   	push   edi
  40d08b:	8d 04 0a             	lea    eax,[edx+ecx*1]
  40d08e:	55                   	push   ebp
  40d08f:	50                   	push   eax
  40d090:	e8 1b 24 00 00       	call   0x40f4b0
  40d095:	83 c4 0c             	add    esp,0xc
  40d098:	b8 01 00 00 00       	mov    eax,0x1
  40d09d:	01 7b 58             	add    DWORD PTR [ebx+0x58],edi
  40d0a0:	5f                   	pop    edi
  40d0a1:	5e                   	pop    esi
  40d0a2:	5d                   	pop    ebp
  40d0a3:	5b                   	pop    ebx
  40d0a4:	c3                   	ret
  40d0a5:	be 40 00 00 00       	mov    esi,0x40
  40d0aa:	8d 04 0a             	lea    eax,[edx+ecx*1]
  40d0ad:	2b f1                	sub    esi,ecx
  40d0af:	56                   	push   esi
  40d0b0:	55                   	push   ebp
  40d0b1:	50                   	push   eax
  40d0b2:	e8 f9 23 00 00       	call   0x40f4b0
  40d0b7:	6a 01                	push   0x1
  40d0b9:	8d 43 18             	lea    eax,[ebx+0x18]
  40d0bc:	50                   	push   eax
  40d0bd:	53                   	push   ebx
  40d0be:	e8 bd 6e ff ff       	call   0x403f80
  40d0c3:	6a 40                	push   0x40
  40d0c5:	8d 43 18             	lea    eax,[ebx+0x18]
  40d0c8:	c7 43 58 00 00 00 00 	mov    DWORD PTR [ebx+0x58],0x0
  40d0cf:	6a 00                	push   0x0
  40d0d1:	50                   	push   eax
  40d0d2:	03 ee                	add    ebp,esi
  40d0d4:	2b fe                	sub    edi,esi
  40d0d6:	e8 55 29 00 00       	call   0x40fa30
  40d0db:	83 c4 24             	add    esp,0x24
  40d0de:	8b f7                	mov    esi,edi
  40d0e0:	c1 ee 06             	shr    esi,0x6
  40d0e3:	85 f6                	test   esi,esi
  40d0e5:	74 12                	je     0x40d0f9
  40d0e7:	56                   	push   esi
  40d0e8:	55                   	push   ebp
  40d0e9:	53                   	push   ebx
  40d0ea:	e8 91 6e ff ff       	call   0x403f80
  40d0ef:	c1 e6 06             	shl    esi,0x6
  40d0f2:	83 c4 0c             	add    esp,0xc
  40d0f5:	03 ee                	add    ebp,esi
  40d0f7:	2b fe                	sub    edi,esi
  40d0f9:	85 ff                	test   edi,edi
  40d0fb:	74 11                	je     0x40d10e
  40d0fd:	57                   	push   edi
  40d0fe:	8d 43 18             	lea    eax,[ebx+0x18]
  40d101:	89 7b 58             	mov    DWORD PTR [ebx+0x58],edi
  40d104:	55                   	push   ebp
  40d105:	50                   	push   eax
  40d106:	e8 a5 23 00 00       	call   0x40f4b0
  40d10b:	83 c4 0c             	add    esp,0xc
  40d10e:	5f                   	pop    edi
  40d10f:	5e                   	pop    esi
  40d110:	5d                   	pop    ebp
  40d111:	b8 01 00 00 00       	mov    eax,0x1
  40d116:	5b                   	pop    ebx
  40d117:	c3                   	ret
  40d118:	cc                   	int3
  40d119:	cc                   	int3
  40d11a:	cc                   	int3
  40d11b:	cc                   	int3
  40d11c:	cc                   	int3
  40d11d:	cc                   	int3
  40d11e:	cc                   	int3
  40d11f:	cc                   	int3
