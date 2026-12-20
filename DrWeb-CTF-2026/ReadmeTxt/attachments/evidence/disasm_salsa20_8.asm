
/mnt/data/drweb_staging/artifacts/encrypted/Crypt.exe:     file format pei-i386


Disassembly of section .text:

0040c250 <.text+0xb250>:
  40c250:	55                   	push   ebp
  40c251:	8b ec                	mov    ebp,esp
  40c253:	83 ec 4c             	sub    esp,0x4c
  40c256:	53                   	push   ebx
  40c257:	56                   	push   esi
  40c258:	8b f1                	mov    esi,ecx
  40c25a:	c7 45 bc 00 00 00 00 	mov    DWORD PTR [ebp-0x44],0x0
  40c261:	8d 56 44             	lea    edx,[esi+0x44]
  40c264:	89 75 e4             	mov    DWORD PTR [ebp-0x1c],esi
  40c267:	57                   	push   edi
  40c268:	83 3e 00             	cmp    DWORD PTR [esi],0x0
  40c26b:	0f 10 46 04          	movups xmm0,XMMWORD PTR [esi+0x4]
  40c26f:	0f 11 02             	movups XMMWORD PTR [edx],xmm0
  40c272:	0f 10 46 14          	movups xmm0,XMMWORD PTR [esi+0x14]
  40c276:	0f 11 42 10          	movups XMMWORD PTR [edx+0x10],xmm0
  40c27a:	0f 10 46 24          	movups xmm0,XMMWORD PTR [esi+0x24]
  40c27e:	0f 11 42 20          	movups XMMWORD PTR [edx+0x20],xmm0
  40c282:	0f 10 46 34          	movups xmm0,XMMWORD PTR [esi+0x34]
  40c286:	0f 11 42 30          	movups XMMWORD PTR [edx+0x30],xmm0
  40c28a:	0f 86 2c 02 00 00    	jbe    0x40c4bc
  40c290:	8b 42 10             	mov    eax,DWORD PTR [edx+0x10]
  40c293:	8b 0a                	mov    ecx,DWORD PTR [edx]
  40c295:	8b 7a 30             	mov    edi,DWORD PTR [edx+0x30]
  40c298:	89 45 d4             	mov    DWORD PTR [ebp-0x2c],eax
  40c29b:	8b 42 20             	mov    eax,DWORD PTR [edx+0x20]
  40c29e:	8b 5a 04             	mov    ebx,DWORD PTR [edx+0x4]
  40c2a1:	8b 72 28             	mov    esi,DWORD PTR [edx+0x28]
  40c2a4:	89 45 cc             	mov    DWORD PTR [ebp-0x34],eax
  40c2a7:	8b 42 14             	mov    eax,DWORD PTR [edx+0x14]
  40c2aa:	89 45 d0             	mov    DWORD PTR [ebp-0x30],eax
  40c2ad:	8b 42 24             	mov    eax,DWORD PTR [edx+0x24]
  40c2b0:	89 45 c8             	mov    DWORD PTR [ebp-0x38],eax
  40c2b3:	8b 42 34             	mov    eax,DWORD PTR [edx+0x34]
  40c2b6:	89 45 c4             	mov    DWORD PTR [ebp-0x3c],eax
  40c2b9:	8b 42 18             	mov    eax,DWORD PTR [edx+0x18]
  40c2bc:	89 45 f8             	mov    DWORD PTR [ebp-0x8],eax
  40c2bf:	8b 42 38             	mov    eax,DWORD PTR [edx+0x38]
  40c2c2:	89 45 c0             	mov    DWORD PTR [ebp-0x40],eax
  40c2c5:	8b 42 08             	mov    eax,DWORD PTR [edx+0x8]
  40c2c8:	89 45 e0             	mov    DWORD PTR [ebp-0x20],eax
  40c2cb:	8b 42 3c             	mov    eax,DWORD PTR [edx+0x3c]
  40c2ce:	89 45 fc             	mov    DWORD PTR [ebp-0x4],eax
  40c2d1:	8b 42 2c             	mov    eax,DWORD PTR [edx+0x2c]
  40c2d4:	89 45 f4             	mov    DWORD PTR [ebp-0xc],eax
  40c2d7:	8b 42 0c             	mov    eax,DWORD PTR [edx+0xc]
  40c2da:	89 45 dc             	mov    DWORD PTR [ebp-0x24],eax
  40c2dd:	8b 42 1c             	mov    eax,DWORD PTR [edx+0x1c]
  40c2e0:	89 4d e8             	mov    DWORD PTR [ebp-0x18],ecx
  40c2e3:	89 45 d8             	mov    DWORD PTR [ebp-0x28],eax
  40c2e6:	eb 0b                	jmp    0x40c2f3
  40c2e8:	0f 1f 84 00 00 00 00 	nop    DWORD PTR [eax+eax*1+0x0]
  40c2ef:	00 
  40c2f0:	8b 75 ec             	mov    esi,DWORD PTR [ebp-0x14]
  40c2f3:	8b 55 d0             	mov    edx,DWORD PTR [ebp-0x30]
  40c2f6:	8d 04 0f             	lea    eax,[edi+ecx*1]
  40c2f9:	c1 c0 07             	rol    eax,0x7
  40c2fc:	33 45 d4             	xor    eax,DWORD PTR [ebp-0x2c]
  40c2ff:	03 c8                	add    ecx,eax
  40c301:	89 45 d4             	mov    DWORD PTR [ebp-0x2c],eax
  40c304:	c1 c1 09             	rol    ecx,0x9
  40c307:	33 4d cc             	xor    ecx,DWORD PTR [ebp-0x34]
  40c30a:	03 c1                	add    eax,ecx
  40c30c:	89 4d cc             	mov    DWORD PTR [ebp-0x34],ecx
  40c30f:	c1 c0 0d             	rol    eax,0xd
  40c312:	33 f8                	xor    edi,eax
  40c314:	8d 04 13             	lea    eax,[ebx+edx*1]
  40c317:	c1 c0 07             	rol    eax,0x7
  40c31a:	33 45 c8             	xor    eax,DWORD PTR [ebp-0x38]
  40c31d:	89 45 c8             	mov    DWORD PTR [ebp-0x38],eax
  40c320:	89 7d b8             	mov    DWORD PTR [ebp-0x48],edi
  40c323:	03 f9                	add    edi,ecx
  40c325:	c1 c7 12             	rol    edi,0x12
  40c328:	8d 0c 10             	lea    ecx,[eax+edx*1]
  40c32b:	33 7d e8             	xor    edi,DWORD PTR [ebp-0x18]
  40c32e:	c1 c1 09             	rol    ecx,0x9
  40c331:	33 4d c4             	xor    ecx,DWORD PTR [ebp-0x3c]
  40c334:	03 c1                	add    eax,ecx
  40c336:	89 4d b4             	mov    DWORD PTR [ebp-0x4c],ecx
  40c339:	c1 c0 0d             	rol    eax,0xd
  40c33c:	33 d8                	xor    ebx,eax
  40c33e:	89 5d f0             	mov    DWORD PTR [ebp-0x10],ebx
  40c341:	03 d9                	add    ebx,ecx
  40c343:	8b 4d f8             	mov    ecx,DWORD PTR [ebp-0x8]
  40c346:	c1 c3 12             	rol    ebx,0x12
  40c349:	33 da                	xor    ebx,edx
  40c34b:	89 5d c4             	mov    DWORD PTR [ebp-0x3c],ebx
  40c34e:	8d 04 31             	lea    eax,[ecx+esi*1]
  40c351:	8b 5d f4             	mov    ebx,DWORD PTR [ebp-0xc]
  40c354:	c1 c0 07             	rol    eax,0x7
  40c357:	33 45 c0             	xor    eax,DWORD PTR [ebp-0x40]
  40c35a:	89 45 c0             	mov    DWORD PTR [ebp-0x40],eax
  40c35d:	8d 14 30             	lea    edx,[eax+esi*1]
  40c360:	c1 c2 09             	rol    edx,0x9
  40c363:	33 55 e0             	xor    edx,DWORD PTR [ebp-0x20]
  40c366:	03 c2                	add    eax,edx
  40c368:	c1 c0 0d             	rol    eax,0xd
  40c36b:	33 c8                	xor    ecx,eax
  40c36d:	89 4d f8             	mov    DWORD PTR [ebp-0x8],ecx
  40c370:	8d 04 11             	lea    eax,[ecx+edx*1]
  40c373:	c1 c0 12             	rol    eax,0x12
  40c376:	33 f0                	xor    esi,eax
  40c378:	8b 45 fc             	mov    eax,DWORD PTR [ebp-0x4]
  40c37b:	89 75 ec             	mov    DWORD PTR [ebp-0x14],esi
  40c37e:	8d 0c 03             	lea    ecx,[ebx+eax*1]
  40c381:	c1 c1 07             	rol    ecx,0x7
  40c384:	33 4d dc             	xor    ecx,DWORD PTR [ebp-0x24]
  40c387:	8d 34 01             	lea    esi,[ecx+eax*1]
  40c38a:	c1 c6 09             	rol    esi,0x9
  40c38d:	33 75 d8             	xor    esi,DWORD PTR [ebp-0x28]
  40c390:	8d 04 0e             	lea    eax,[esi+ecx*1]
  40c393:	c1 c0 0d             	rol    eax,0xd
  40c396:	33 d8                	xor    ebx,eax
  40c398:	89 5d f4             	mov    DWORD PTR [ebp-0xc],ebx
  40c39b:	8d 04 33             	lea    eax,[ebx+esi*1]
  40c39e:	8b 5d f0             	mov    ebx,DWORD PTR [ebp-0x10]
  40c3a1:	c1 c0 12             	rol    eax,0x12
  40c3a4:	31 45 fc             	xor    DWORD PTR [ebp-0x4],eax
  40c3a7:	8d 04 39             	lea    eax,[ecx+edi*1]
  40c3aa:	c1 c0 07             	rol    eax,0x7
  40c3ad:	33 d8                	xor    ebx,eax
  40c3af:	8b 45 e4             	mov    eax,DWORD PTR [ebp-0x1c]
  40c3b2:	89 5d f0             	mov    DWORD PTR [ebp-0x10],ebx
  40c3b5:	89 58 48             	mov    DWORD PTR [eax+0x48],ebx
  40c3b8:	03 df                	add    ebx,edi
  40c3ba:	c1 c3 09             	rol    ebx,0x9
  40c3bd:	33 da                	xor    ebx,edx
  40c3bf:	8d 50 44             	lea    edx,[eax+0x44]
  40c3c2:	8b 45 f0             	mov    eax,DWORD PTR [ebp-0x10]
  40c3c5:	03 c3                	add    eax,ebx
  40c3c7:	89 5d e0             	mov    DWORD PTR [ebp-0x20],ebx
  40c3ca:	c1 c0 0d             	rol    eax,0xd
  40c3cd:	33 c1                	xor    eax,ecx
  40c3cf:	89 5a 08             	mov    DWORD PTR [edx+0x8],ebx
  40c3d2:	89 45 dc             	mov    DWORD PTR [ebp-0x24],eax
  40c3d5:	8b 4d d4             	mov    ecx,DWORD PTR [ebp-0x2c]
  40c3d8:	89 42 0c             	mov    DWORD PTR [edx+0xc],eax
  40c3db:	03 c3                	add    eax,ebx
  40c3dd:	8b 5d c4             	mov    ebx,DWORD PTR [ebp-0x3c]
  40c3e0:	c1 c0 12             	rol    eax,0x12
  40c3e3:	33 c7                	xor    eax,edi
  40c3e5:	8b 7d f8             	mov    edi,DWORD PTR [ebp-0x8]
  40c3e8:	89 45 e8             	mov    DWORD PTR [ebp-0x18],eax
  40c3eb:	89 02                	mov    DWORD PTR [edx],eax
  40c3ed:	8d 04 19             	lea    eax,[ecx+ebx*1]
  40c3f0:	c1 c0 07             	rol    eax,0x7
  40c3f3:	33 f8                	xor    edi,eax
  40c3f5:	89 7a 18             	mov    DWORD PTR [edx+0x18],edi
  40c3f8:	89 7d f8             	mov    DWORD PTR [ebp-0x8],edi
  40c3fb:	8d 04 1f             	lea    eax,[edi+ebx*1]
  40c3fe:	c1 c0 09             	rol    eax,0x9
  40c401:	33 c6                	xor    eax,esi
  40c403:	89 42 1c             	mov    DWORD PTR [edx+0x1c],eax
  40c406:	89 45 d8             	mov    DWORD PTR [ebp-0x28],eax
  40c409:	8d 34 07             	lea    esi,[edi+eax*1]
  40c40c:	8b 7d b8             	mov    edi,DWORD PTR [ebp-0x48]
  40c40f:	c1 c6 0d             	rol    esi,0xd
  40c412:	33 f1                	xor    esi,ecx
  40c414:	8b 4d c8             	mov    ecx,DWORD PTR [ebp-0x38]
  40c417:	03 c6                	add    eax,esi
  40c419:	89 72 10             	mov    DWORD PTR [edx+0x10],esi
  40c41c:	c1 c0 12             	rol    eax,0x12
  40c41f:	33 c3                	xor    eax,ebx
  40c421:	89 75 d4             	mov    DWORD PTR [ebp-0x2c],esi
  40c424:	8b 5d ec             	mov    ebx,DWORD PTR [ebp-0x14]
  40c427:	8b 75 f4             	mov    esi,DWORD PTR [ebp-0xc]
  40c42a:	89 42 14             	mov    DWORD PTR [edx+0x14],eax
  40c42d:	89 45 d0             	mov    DWORD PTR [ebp-0x30],eax
  40c430:	8d 04 0b             	lea    eax,[ebx+ecx*1]
  40c433:	c1 c0 07             	rol    eax,0x7
  40c436:	33 f0                	xor    esi,eax
  40c438:	89 72 2c             	mov    DWORD PTR [edx+0x2c],esi
  40c43b:	89 75 f4             	mov    DWORD PTR [ebp-0xc],esi
  40c43e:	8d 04 1e             	lea    eax,[esi+ebx*1]
  40c441:	c1 c0 09             	rol    eax,0x9
  40c444:	33 45 cc             	xor    eax,DWORD PTR [ebp-0x34]
  40c447:	03 f0                	add    esi,eax
  40c449:	89 42 20             	mov    DWORD PTR [edx+0x20],eax
  40c44c:	89 45 cc             	mov    DWORD PTR [ebp-0x34],eax
  40c44f:	c1 c6 0d             	rol    esi,0xd
  40c452:	33 f1                	xor    esi,ecx
  40c454:	8b 4d c0             	mov    ecx,DWORD PTR [ebp-0x40]
  40c457:	03 c6                	add    eax,esi
  40c459:	89 72 24             	mov    DWORD PTR [edx+0x24],esi
  40c45c:	c1 c0 12             	rol    eax,0x12
  40c45f:	33 d8                	xor    ebx,eax
  40c461:	89 75 c8             	mov    DWORD PTR [ebp-0x38],esi
  40c464:	89 5a 28             	mov    DWORD PTR [edx+0x28],ebx
  40c467:	89 5d ec             	mov    DWORD PTR [ebp-0x14],ebx
  40c46a:	8b 5d fc             	mov    ebx,DWORD PTR [ebp-0x4]
  40c46d:	8d 04 19             	lea    eax,[ecx+ebx*1]
  40c470:	c1 c0 07             	rol    eax,0x7
  40c473:	33 f8                	xor    edi,eax
  40c475:	89 7a 30             	mov    DWORD PTR [edx+0x30],edi
  40c478:	8d 04 1f             	lea    eax,[edi+ebx*1]
  40c47b:	c1 c0 09             	rol    eax,0x9
  40c47e:	33 45 b4             	xor    eax,DWORD PTR [ebp-0x4c]
  40c481:	89 42 34             	mov    DWORD PTR [edx+0x34],eax
  40c484:	89 45 c4             	mov    DWORD PTR [ebp-0x3c],eax
  40c487:	8d 34 07             	lea    esi,[edi+eax*1]
  40c48a:	c1 c6 0d             	rol    esi,0xd
  40c48d:	33 f1                	xor    esi,ecx
  40c48f:	8b 4d e8             	mov    ecx,DWORD PTR [ebp-0x18]
  40c492:	03 c6                	add    eax,esi
  40c494:	89 72 38             	mov    DWORD PTR [edx+0x38],esi
  40c497:	c1 c0 12             	rol    eax,0x12
  40c49a:	33 d8                	xor    ebx,eax
  40c49c:	89 75 c0             	mov    DWORD PTR [ebp-0x40],esi
  40c49f:	8b 45 bc             	mov    eax,DWORD PTR [ebp-0x44]
  40c4a2:	8b 75 e4             	mov    esi,DWORD PTR [ebp-0x1c]
  40c4a5:	83 c0 02             	add    eax,0x2
  40c4a8:	89 5a 3c             	mov    DWORD PTR [edx+0x3c],ebx
  40c4ab:	89 5d fc             	mov    DWORD PTR [ebp-0x4],ebx
  40c4ae:	8b 5d f0             	mov    ebx,DWORD PTR [ebp-0x10]
  40c4b1:	3b 06                	cmp    eax,DWORD PTR [esi]
  40c4b3:	89 45 bc             	mov    DWORD PTR [ebp-0x44],eax
  40c4b6:	0f 82 34 fe ff ff    	jb     0x40c2f0
  40c4bc:	8d 5e 44             	lea    ebx,[esi+0x44]
  40c4bf:	bf 04 00 00 00       	mov    edi,0x4
  40c4c4:	8b cb                	mov    ecx,ebx
  40c4c6:	8d 42 0c             	lea    eax,[edx+0xc]
  40c4c9:	2b ce                	sub    ecx,esi
  40c4cb:	8d 56 08             	lea    edx,[esi+0x8]
  40c4ce:	89 4d b4             	mov    DWORD PTR [ebp-0x4c],ecx
  40c4d1:	8b f1                	mov    esi,ecx
  40c4d3:	8b 4a fc             	mov    ecx,DWORD PTR [edx-0x4]
  40c4d6:	8d 52 10             	lea    edx,[edx+0x10]
  40c4d9:	01 48 f4             	add    DWORD PTR [eax-0xc],ecx
  40c4dc:	8d 40 10             	lea    eax,[eax+0x10]
  40c4df:	8b 4a f0             	mov    ecx,DWORD PTR [edx-0x10]
  40c4e2:	01 48 e8             	add    DWORD PTR [eax-0x18],ecx
  40c4e5:	8b 4a f4             	mov    ecx,DWORD PTR [edx-0xc]
  40c4e8:	01 4c 16 f0          	add    DWORD PTR [esi+edx*1-0x10],ecx
  40c4ec:	8b 4a f8             	mov    ecx,DWORD PTR [edx-0x8]
  40c4ef:	01 48 f0             	add    DWORD PTR [eax-0x10],ecx
  40c4f2:	83 ef 01             	sub    edi,0x1
  40c4f5:	75 dc                	jne    0x40c4d3
  40c4f7:	8b 75 e4             	mov    esi,DWORD PTR [ebp-0x1c]
  40c4fa:	83 46 24 01          	add    DWORD PTR [esi+0x24],0x1
  40c4fe:	89 9e 88 00 00 00    	mov    DWORD PTR [esi+0x88],ebx
  40c504:	11 7e 28             	adc    DWORD PTR [esi+0x28],edi
  40c507:	5f                   	pop    edi
  40c508:	c7 86 84 00 00 00 40 	mov    DWORD PTR [esi+0x84],0x40
  40c50f:	00 00 00 
  40c512:	5e                   	pop    esi
  40c513:	5b                   	pop    ebx
  40c514:	8b e5                	mov    esp,ebp
  40c516:	5d                   	pop    ebp
  40c517:	c3                   	ret
  40c518:	cc                   	int3
  40c519:	cc                   	int3
  40c51a:	cc                   	int3
  40c51b:	cc                   	int3
  40c51c:	cc                   	int3
  40c51d:	cc                   	int3
  40c51e:	cc                   	int3
  40c51f:	cc                   	int3
