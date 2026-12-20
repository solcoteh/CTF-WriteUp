libluajava_x86.so:     file format elf32-i386
libluajava_x86.so:     file format elf32-i386


Disassembly of section .text:

0002cf80 <JNI_OnLoad@@Base+0x23770>:
   2cf80:	55                   	push   ebp
   2cf81:	b9 0b 00 00 00       	mov    ecx,0xb
   2cf86:	57                   	push   edi
   2cf87:	31 ff                	xor    edi,edi
   2cf89:	56                   	push   esi
   2cf8a:	be 4f ec c4 4e       	mov    esi,0x4ec4ec4f
   2cf8f:	eb 0f                	jmp    2cfa0 <JNI_OnLoad@@Base+0x23790>
   2cf91:	90                   	nop
   2cf92:	90                   	nop
   2cf93:	90                   	nop
   2cf94:	90                   	nop
   2cf95:	90                   	nop
   2cf96:	90                   	nop
   2cf97:	90                   	nop
   2cf98:	90                   	nop
   2cf99:	90                   	nop
   2cf9a:	90                   	nop
   2cf9b:	90                   	nop
   2cf9c:	90                   	nop
   2cf9d:	90                   	nop
   2cf9e:	90                   	nop
   2cf9f:	90                   	nop
   2cfa0:	83 c7 01             	add    edi,0x1
   2cfa3:	83 ff 1a             	cmp    edi,0x1a
   2cfa6:	0f 84 fc 00 00 00    	je     2d0a8 <JNI_OnLoad@@Base+0x23898>
   2cfac:	89 c8                	mov    eax,ecx
   2cfae:	f7 ee                	imul   esi
   2cfb0:	89 c8                	mov    eax,ecx
   2cfb2:	c1 f8 1f             	sar    eax,0x1f
   2cfb5:	c1 fa 03             	sar    edx,0x3
   2cfb8:	29 c2                	sub    edx,eax
   2cfba:	89 c8                	mov    eax,ecx
   2cfbc:	6b d2 1a             	imul   edx,edx,0x1a
   2cfbf:	83 c1 0b             	add    ecx,0xb
   2cfc2:	29 d0                	sub    eax,edx
   2cfc4:	83 f8 01             	cmp    eax,0x1
   2cfc7:	75 d7                	jne    2cfa0 <JNI_OnLoad@@Base+0x23790>
   2cfc9:	8b 74 24 10          	mov    esi,DWORD PTR [esp+0x10]
   2cfcd:	8b 6c 24 14          	mov    ebp,DWORD PTR [esp+0x14]
   2cfd1:	8b 44 24 14          	mov    eax,DWORD PTR [esp+0x14]
   2cfd5:	01 f5                	add    ebp,esi
   2cfd7:	85 c0                	test   eax,eax
   2cfd9:	7f 30                	jg     2d00b <JNI_OnLoad@@Base+0x237fb>
   2cfdb:	eb 6d                	jmp    2d04a <JNI_OnLoad@@Base+0x2383a>
   2cfdd:	8d 76 00             	lea    esi,[esi+0x0]
   2cfe0:	0f be c8             	movsx  ecx,al
   2cfe3:	b8 4f ec c4 4e       	mov    eax,0x4ec4ec4f
   2cfe8:	83 e9 2f             	sub    ecx,0x2f
   2cfeb:	0f af cf             	imul   ecx,edi
   2cfee:	f7 e9                	imul   ecx
   2cff0:	89 c8                	mov    eax,ecx
   2cff2:	c1 f8 1f             	sar    eax,0x1f
   2cff5:	c1 fa 03             	sar    edx,0x3
   2cff8:	29 c2                	sub    edx,eax
   2cffa:	6b d2 1a             	imul   edx,edx,0x1a
   2cffd:	29 d1                	sub    ecx,edx
   2cfff:	83 c1 41             	add    ecx,0x41
   2d002:	88 0e                	mov    BYTE PTR [esi],cl
   2d004:	83 c6 01             	add    esi,0x1
   2d007:	39 ee                	cmp    esi,ebp
   2d009:	74 3f                	je     2d04a <JNI_OnLoad@@Base+0x2383a>
   2d00b:	0f b6 06             	movzx  eax,BYTE PTR [esi]
   2d00e:	8d 50 bf             	lea    edx,[eax-0x41]
   2d011:	80 fa 19             	cmp    dl,0x19
   2d014:	76 ca                	jbe    2cfe0 <JNI_OnLoad@@Base+0x237d0>
   2d016:	8d 50 9f             	lea    edx,[eax-0x61]
   2d019:	80 fa 19             	cmp    dl,0x19
   2d01c:	77 42                	ja     2d060 <JNI_OnLoad@@Base+0x23850>
   2d01e:	0f be c8             	movsx  ecx,al
   2d021:	b8 4f ec c4 4e       	mov    eax,0x4ec4ec4f
   2d026:	83 e9 4f             	sub    ecx,0x4f
   2d029:	83 c6 01             	add    esi,0x1
   2d02c:	0f af cf             	imul   ecx,edi
   2d02f:	f7 e9                	imul   ecx
   2d031:	89 c8                	mov    eax,ecx
   2d033:	c1 f8 1f             	sar    eax,0x1f
   2d036:	c1 fa 03             	sar    edx,0x3
   2d039:	29 c2                	sub    edx,eax
   2d03b:	6b d2 1a             	imul   edx,edx,0x1a
   2d03e:	29 d1                	sub    ecx,edx
   2d040:	83 c1 61             	add    ecx,0x61
   2d043:	88 4e ff             	mov    BYTE PTR [esi-0x1],cl
   2d046:	39 ee                	cmp    esi,ebp
   2d048:	75 c1                	jne    2d00b <JNI_OnLoad@@Base+0x237fb>
   2d04a:	8b 44 24 10          	mov    eax,DWORD PTR [esp+0x10]
   2d04e:	8b 7c 24 14          	mov    edi,DWORD PTR [esp+0x14]
   2d052:	c6 04 38 00          	mov    BYTE PTR [eax+edi*1],0x0
   2d056:	5e                   	pop    esi
   2d057:	5f                   	pop    edi
   2d058:	5d                   	pop    ebp
   2d059:	c3                   	ret
   2d05a:	8d b6 00 00 00 00    	lea    esi,[esi+0x0]
   2d060:	8d 50 d0             	lea    edx,[eax-0x30]
   2d063:	80 fa 09             	cmp    dl,0x9
   2d066:	77 30                	ja     2d098 <JNI_OnLoad@@Base+0x23888>
   2d068:	0f be c8             	movsx  ecx,al
   2d06b:	ba 67 66 66 66       	mov    edx,0x66666667
   2d070:	83 e9 2e             	sub    ecx,0x2e
   2d073:	89 c8                	mov    eax,ecx
   2d075:	f7 ea                	imul   edx
   2d077:	89 c8                	mov    eax,ecx
   2d079:	c1 f8 1f             	sar    eax,0x1f
   2d07c:	c1 fa 02             	sar    edx,0x2
   2d07f:	29 c2                	sub    edx,eax
   2d081:	8d 04 92             	lea    eax,[edx+edx*4]
   2d084:	01 c0                	add    eax,eax
   2d086:	29 c1                	sub    ecx,eax
   2d088:	83 c1 30             	add    ecx,0x30
   2d08b:	88 0e                	mov    BYTE PTR [esi],cl
   2d08d:	e9 72 ff ff ff       	jmp    2d004 <JNI_OnLoad@@Base+0x237f4>
   2d092:	8d b6 00 00 00 00    	lea    esi,[esi+0x0]
   2d098:	3c 60                	cmp    al,0x60
   2d09a:	0f 85 64 ff ff ff    	jne    2d004 <JNI_OnLoad@@Base+0x237f4>
   2d0a0:	c6 06 20             	mov    BYTE PTR [esi],0x20
   2d0a3:	e9 5c ff ff ff       	jmp    2d004 <JNI_OnLoad@@Base+0x237f4>
   2d0a8:	bf ff ff ff ff       	mov    edi,0xffffffff
   2d0ad:	e9 17 ff ff ff       	jmp    2cfc9 <JNI_OnLoad@@Base+0x237b9>
   2d0b2:	8d b4 26 00 00 00 00 	lea    esi,[esi+eiz*1+0x0]
   2d0b9:	8d bc 27 00 00 00 00 	lea    edi,[edi+eiz*1+0x0]
   2d0c0:	55                   	push   ebp
   2d0c1:	57                   	push   edi
   2d0c2:	89 c7                	mov    edi,eax
   2d0c4:	56                   	push   esi
   2d0c5:	53                   	push   ebx
   2d0c6:	e8 25 7c fd ff       	call   4cf0 <strcoll@plt+0x160>
   2d0cb:	81 c3 01 dc 01 00    	add    ebx,0x1dc01
   2d0d1:	8d 64 24 b4          	lea    esp,[esp-0x4c]
   2d0d5:	8b b3 fc ff ff ff    	mov    esi,DWORD PTR [ebx-0x4]
   2d0db:	8d 6c 24 10          	lea    ebp,[esp+0x10]
   2d0df:	c7 44 24 08 01 00 00 	mov    DWORD PTR [esp+0x8],0x1
   2d0e6:	00 
   2d0e7:	89 6c 24 04          	mov    DWORD PTR [esp+0x4],ebp
   2d0eb:	8b 06                	mov    eax,DWORD PTR [esi]
   2d0ed:	89 44 24 3c          	mov    DWORD PTR [esp+0x3c],eax
   2d0f1:	8b 47 04             	mov    eax,DWORD PTR [edi+0x4]
   2d0f4:	89 04 24             	mov    DWORD PTR [esp],eax
   2d0f7:	e8 24 59 00 00       	call   32a20 <JNI_OnLoad@@Base+0x29210>
   2d0fc:	85 c0                	test   eax,eax
   2d0fe:	0f 85 da 00 00 00    	jne    2d1de <JNI_OnLoad@@Base+0x239ce>
   2d104:	0f b6 44 24 10       	movzx  eax,BYTE PTR [esp+0x10]
   2d109:	89 44 24 10          	mov    DWORD PTR [esp+0x10],eax
   2d10d:	3d ff 00 00 00       	cmp    eax,0xff
   2d112:	0f 84 88 00 00 00    	je     2d1a0 <JNI_OnLoad@@Base+0x23990>
   2d118:	85 c0                	test   eax,eax
   2d11a:	0f 84 a0 00 00 00    	je     2d1c0 <JNI_OnLoad@@Base+0x239b0>
   2d120:	83 e8 01             	sub    eax,0x1
   2d123:	89 44 24 10          	mov    DWORD PTR [esp+0x10],eax
   2d127:	83 f8 28             	cmp    eax,0x28
   2d12a:	76 3c                	jbe    2d168 <JNI_OnLoad@@Base+0x23958>
   2d12c:	89 44 24 04          	mov    DWORD PTR [esp+0x4],eax
   2d130:	8b 07                	mov    eax,DWORD PTR [edi]
   2d132:	89 04 24             	mov    DWORD PTR [esp],eax
   2d135:	e8 06 81 ff ff       	call   25240 <JNI_OnLoad@@Base+0x1ba30>
   2d13a:	89 c5                	mov    ebp,eax
   2d13c:	8d 50 10             	lea    edx,[eax+0x10]
   2d13f:	8b 44 24 10          	mov    eax,DWORD PTR [esp+0x10]
   2d143:	89 04 24             	mov    DWORD PTR [esp],eax
   2d146:	89 f8                	mov    eax,edi
   2d148:	e8 23 fc ff ff       	call   2cd70 <JNI_OnLoad@@Base+0x23560>
   2d14d:	89 e8                	mov    eax,ebp
   2d14f:	8b 4c 24 3c          	mov    ecx,DWORD PTR [esp+0x3c]
   2d153:	8b 16                	mov    edx,DWORD PTR [esi]
   2d155:	39 d1                	cmp    ecx,edx
   2d157:	0f 85 88 00 00 00    	jne    2d1e5 <JNI_OnLoad@@Base+0x239d5>
   2d15d:	8d 64 24 4c          	lea    esp,[esp+0x4c]
   2d161:	5b                   	pop    ebx
   2d162:	5e                   	pop    esi
   2d163:	5f                   	pop    edi
   2d164:	5d                   	pop    ebp
   2d165:	c3                   	ret
   2d166:	66 90                	xchg   ax,ax
   2d168:	89 04 24             	mov    DWORD PTR [esp],eax
   2d16b:	8d 6c 24 14          	lea    ebp,[esp+0x14]
   2d16f:	89 ea                	mov    edx,ebp
   2d171:	89 f8                	mov    eax,edi
   2d173:	e8 f8 fb ff ff       	call   2cd70 <JNI_OnLoad@@Base+0x23560>
   2d178:	8b 44 24 10          	mov    eax,DWORD PTR [esp+0x10]
   2d17c:	80 7c 04 13 40       	cmp    BYTE PTR [esp+eax*1+0x13],0x40
   2d181:	8d 50 ff             	lea    edx,[eax-0x1]
   2d184:	c6 44 04 14 00       	mov    BYTE PTR [esp+eax*1+0x14],0x0
   2d189:	74 3d                	je     2d1c8 <JNI_OnLoad@@Base+0x239b8>
   2d18b:	89 44 24 08          	mov    DWORD PTR [esp+0x8],eax
   2d18f:	8b 07                	mov    eax,DWORD PTR [edi]
   2d191:	89 6c 24 04          	mov    DWORD PTR [esp+0x4],ebp
   2d195:	89 04 24             	mov    DWORD PTR [esp],eax
   2d198:	e8 33 81 ff ff       	call   252d0 <JNI_OnLoad@@Base+0x1bac0>
   2d19d:	eb b0                	jmp    2d14f <JNI_OnLoad@@Base+0x2393f>
   2d19f:	90                   	nop
   2d1a0:	89 f8                	mov    eax,edi
   2d1a2:	89 ea                	mov    edx,ebp
   2d1a4:	c7 04 24 04 00 00 00 	mov    DWORD PTR [esp],0x4
   2d1ab:	e8 c0 fb ff ff       	call   2cd70 <JNI_OnLoad@@Base+0x23560>
   2d1b0:	8b 44 24 10          	mov    eax,DWORD PTR [esp+0x10]
   2d1b4:	85 c0                	test   eax,eax
   2d1b6:	0f 85 64 ff ff ff    	jne    2d120 <JNI_OnLoad@@Base+0x23910>
   2d1bc:	8d 74 26 00          	lea    esi,[esi+eiz*1+0x0]
   2d1c0:	31 c0                	xor    eax,eax
   2d1c2:	eb 8b                	jmp    2d14f <JNI_OnLoad@@Base+0x2393f>
   2d1c4:	8d 74 26 00          	lea    esi,[esi+eiz*1+0x0]
   2d1c8:	89 54 24 04          	mov    DWORD PTR [esp+0x4],edx
   2d1cc:	89 2c 24             	mov    DWORD PTR [esp],ebp
   2d1cf:	89 54 24 10          	mov    DWORD PTR [esp+0x10],edx
   2d1d3:	e8 a8 fd ff ff       	call   2cf80 <JNI_OnLoad@@Base+0x23770>
   2d1d8:	8b 44 24 10          	mov    eax,DWORD PTR [esp+0x10]
   2d1dc:	eb ad                	jmp    2d18b <JNI_OnLoad@@Base+0x2397b>
   2d1de:	89 f8                	mov    eax,edi
   2d1e0:	e8 3b fb ff ff       	call   2cd20 <JNI_OnLoad@@Base+0x23510>
   2d1e5:	e8                   	.byte 0xe8
   2d1e6:	e6 7a                	out    0x7a,al
