
/mnt/data/drweb_staging/artifacts/encrypted/Crypt.exe:     file format pei-i386


Disassembly of section .text:

00405520 <.text+0x4520>:
  405520:	55                   	push   ebp
  405521:	8b ec                	mov    ebp,esp
  405523:	6a ff                	push   0xffffffff
  405525:	68 6b 5c 42 00       	push   0x425c6b
  40552a:	64 a1 00 00 00 00    	mov    eax,fs:0x0
  405530:	50                   	push   eax
  405531:	b8 e8 12 00 00       	mov    eax,0x12e8
  405536:	e8 35 90 00 00       	call   0x40e570
  40553b:	a1 54 40 43 00       	mov    eax,ds:0x434054
  405540:	33 c5                	xor    eax,ebp
  405542:	89 45 f0             	mov    DWORD PTR [ebp-0x10],eax
  405545:	56                   	push   esi
  405546:	57                   	push   edi
  405547:	50                   	push   eax
  405548:	8d 45 f4             	lea    eax,[ebp-0xc]
  40554b:	64 a3 00 00 00 00    	mov    fs:0x0,eax
  405551:	83 7d 08 02          	cmp    DWORD PTR [ebp+0x8],0x2
  405555:	8b 75 0c             	mov    esi,DWORD PTR [ebp+0xc]
  405558:	c7 85 1c ed ff ff 00 	mov    DWORD PTR [ebp-0x12e4],0x0
  40555f:	00 00 00 
  405562:	7d 30                	jge    0x405594
  405564:	ba dc 18 43 00       	mov    edx,0x4318dc
  405569:	b9 08 51 43 00       	mov    ecx,0x435108
  40556e:	e8 5d 2e 00 00       	call   0x4083d0
  405573:	8b 16                	mov    edx,DWORD PTR [esi]
  405575:	8b c8                	mov    ecx,eax
  405577:	e8 54 2e 00 00       	call   0x4083d0
  40557c:	8b c8                	mov    ecx,eax
  40557e:	e8 bd 30 00 00       	call   0x408640
  405583:	ba c4 18 43 00       	mov    edx,0x4318c4
  405588:	8b c8                	mov    ecx,eax
  40558a:	e8 41 2e 00 00       	call   0x4083d0
  40558f:	e9 45 08 00 00       	jmp    0x405dd9
  405594:	8b 56 04             	mov    edx,DWORD PTR [esi+0x4]
  405597:	c7 85 60 ef ff ff 00 	mov    DWORD PTR [ebp-0x10a0],0x0
  40559e:	00 00 00 
  4055a1:	8b ca                	mov    ecx,edx
  4055a3:	c7 85 70 ef ff ff 00 	mov    DWORD PTR [ebp-0x1090],0x0
  4055aa:	00 00 00 
  4055ad:	c7 85 74 ef ff ff 0f 	mov    DWORD PTR [ebp-0x108c],0xf
  4055b4:	00 00 00 
  4055b7:	c6 85 60 ef ff ff 00 	mov    BYTE PTR [ebp-0x10a0],0x0
  4055be:	c7 45 fc ff ff ff ff 	mov    DWORD PTR [ebp-0x4],0xffffffff
  4055c5:	8d 71 01             	lea    esi,[ecx+0x1]
  4055c8:	8a 01                	mov    al,BYTE PTR [ecx]
  4055ca:	41                   	inc    ecx
  4055cb:	84 c0                	test   al,al
  4055cd:	75 f9                	jne    0x4055c8
  4055cf:	2b ce                	sub    ecx,esi
  4055d1:	51                   	push   ecx
  4055d2:	52                   	push   edx
  4055d3:	8d 8d 60 ef ff ff    	lea    ecx,[ebp-0x10a0]
  4055d9:	e8 a2 26 00 00       	call   0x407c80
  4055de:	c7 45 fc 01 00 00 00 	mov    DWORD PTR [ebp-0x4],0x1
  4055e5:	8b 85 70 ef ff ff    	mov    eax,DWORD PTR [ebp-0x1090]
  4055eb:	50                   	push   eax
  4055ec:	89 85 18 ed ff ff    	mov    DWORD PTR [ebp-0x12e8],eax
  4055f2:	e8 dc 8a 00 00       	call   0x40e0d3
  4055f7:	8b 95 18 ed ff ff    	mov    edx,DWORD PTR [ebp-0x12e8]
  4055fd:	8d 8d 60 ef ff ff    	lea    ecx,[ebp-0x10a0]
  405603:	83 c4 04             	add    esp,0x4
  405606:	89 85 1c ed ff ff    	mov    DWORD PTR [ebp-0x12e4],eax
  40560c:	83 bd 74 ef ff ff 10 	cmp    DWORD PTR [ebp-0x108c],0x10
  405613:	8d bd 90 fe ff ff    	lea    edi,[ebp-0x170]
  405619:	be 50 19 43 00       	mov    esi,0x431950
  40561e:	c7 85 20 ed ff ff 00 	mov    DWORD PTR [ebp-0x12e0],0x0
  405625:	00 00 00 
  405628:	0f 43 8d 60 ef ff ff 	cmovae ecx,DWORD PTR [ebp-0x10a0]
  40562f:	89 8d 24 ed ff ff    	mov    DWORD PTR [ebp-0x12dc],ecx
  405635:	b9 40 00 00 00       	mov    ecx,0x40
  40563a:	f3 a5                	rep movs DWORD PTR es:[edi],DWORD PTR ds:[esi]
  40563c:	85 d2                	test   edx,edx
  40563e:	74 7e                	je     0x4056be
  405640:	8b bd 24 ed ff ff    	mov    edi,DWORD PTR [ebp-0x12dc]
  405646:	8b f0                	mov    esi,eax
  405648:	2b f8                	sub    edi,eax
  40564a:	89 95 24 ed ff ff    	mov    DWORD PTR [ebp-0x12dc],edx
  405650:	33 d2                	xor    edx,edx
  405652:	8d 42 01             	lea    eax,[edx+0x1]
  405655:	0f b6 d0             	movzx  edx,al
  405658:	8d 76 01             	lea    esi,[esi+0x1]
  40565b:	8a 8c 15 90 fe ff ff 	mov    cl,BYTE PTR [ebp+edx*1-0x170]
  405662:	0f b6 c1             	movzx  eax,cl
  405665:	03 85 20 ed ff ff    	add    eax,DWORD PTR [ebp-0x12e0]
  40566b:	0f b6 c0             	movzx  eax,al
  40566e:	89 85 20 ed ff ff    	mov    DWORD PTR [ebp-0x12e0],eax
  405674:	0f b6 84 05 90 fe ff 	movzx  eax,BYTE PTR [ebp+eax*1-0x170]
  40567b:	ff 
  40567c:	88 84 15 90 fe ff ff 	mov    BYTE PTR [ebp+edx*1-0x170],al
  405683:	8b 85 20 ed ff ff    	mov    eax,DWORD PTR [ebp-0x12e0]
  405689:	88 8c 05 90 fe ff ff 	mov    BYTE PTR [ebp+eax*1-0x170],cl
  405690:	0f b6 84 15 90 fe ff 	movzx  eax,BYTE PTR [ebp+edx*1-0x170]
  405697:	ff 
  405698:	0f b6 c9             	movzx  ecx,cl
  40569b:	03 c8                	add    ecx,eax
  40569d:	0f b6 c1             	movzx  eax,cl
  4056a0:	0f b6 84 05 90 fe ff 	movzx  eax,BYTE PTR [ebp+eax*1-0x170]
  4056a7:	ff 
  4056a8:	32 44 37 ff          	xor    al,BYTE PTR [edi+esi*1-0x1]
  4056ac:	83 ad 24 ed ff ff 01 	sub    DWORD PTR [ebp-0x12dc],0x1
  4056b3:	88 46 ff             	mov    BYTE PTR [esi-0x1],al
  4056b6:	75 9a                	jne    0x405652
  4056b8:	8b 95 18 ed ff ff    	mov    edx,DWORD PTR [ebp-0x12e8]
  4056be:	8d 4a 02             	lea    ecx,[edx+0x2]
  4056c1:	b8 ab aa aa aa       	mov    eax,0xaaaaaaab
  4056c6:	f7 e1                	mul    ecx
  4056c8:	d1 ea                	shr    edx,1
  4056ca:	8d 04 95 01 00 00 00 	lea    eax,[edx*4+0x1]
  4056d1:	50                   	push   eax
  4056d2:	e8 fc 89 00 00       	call   0x40e0d3
  4056d7:	8b f0                	mov    esi,eax
  4056d9:	8d 85 e0 ed ff ff    	lea    eax,[ebp-0x1220]
  4056df:	6a 41                	push   0x41
  4056e1:	6a 00                	push   0x0
  4056e3:	50                   	push   eax
  4056e4:	89 b5 10 ed ff ff    	mov    DWORD PTR [ebp-0x12f0],esi
  4056ea:	e8 41 a3 00 00       	call   0x40fa30
  4056ef:	68 e8 18 43 00       	push   0x4318e8
  4056f4:	8d 85 e0 ed ff ff    	lea    eax,[ebp-0x1220]
  4056fa:	6a 41                	push   0x41
  4056fc:	50                   	push   eax
  4056fd:	e8 db e0 00 00       	call   0x4137dd
  405702:	8b 8d 18 ed ff ff    	mov    ecx,DWORD PTR [ebp-0x12e8]
  405708:	33 d2                	xor    edx,edx
  40570a:	83 c4 1c             	add    esp,0x1c
  40570d:	89 95 20 ed ff ff    	mov    DWORD PTR [ebp-0x12e0],edx
  405713:	33 ff                	xor    edi,edi
  405715:	85 c9                	test   ecx,ecx
  405717:	0f 84 f6 00 00 00    	je     0x405813
  40571d:	0f 1f 00             	nop    DWORD PTR [eax]
  405720:	33 c0                	xor    eax,eax
  405722:	3b f9                	cmp    edi,ecx
  405724:	73 11                	jae    0x405737
  405726:	8b 8d 1c ed ff ff    	mov    ecx,DWORD PTR [ebp-0x12e4]
  40572c:	ff 85 1c ed ff ff    	inc    DWORD PTR [ebp-0x12e4]
  405732:	47                   	inc    edi
  405733:	8a 09                	mov    cl,BYTE PTR [ecx]
  405735:	eb 12                	jmp    0x405749
  405737:	83 f8 03             	cmp    eax,0x3
  40573a:	0f 83 b6 06 00 00    	jae    0x405df6
  405740:	42                   	inc    edx
  405741:	32 c9                	xor    cl,cl
  405743:	89 95 20 ed ff ff    	mov    DWORD PTR [ebp-0x12e0],edx
  405749:	88 8c 05 14 ed ff ff 	mov    BYTE PTR [ebp+eax*1-0x12ec],cl
  405750:	40                   	inc    eax
  405751:	8b 8d 18 ed ff ff    	mov    ecx,DWORD PTR [ebp-0x12e8]
  405757:	83 f8 03             	cmp    eax,0x3
  40575a:	7c c6                	jl     0x405722
  40575c:	8a 8d 14 ed ff ff    	mov    cl,BYTE PTR [ebp-0x12ec]
  405762:	8a 95 15 ed ff ff    	mov    dl,BYTE PTR [ebp-0x12eb]
  405768:	8a c1                	mov    al,cl
  40576a:	c0 f8 02             	sar    al,0x2
  40576d:	80 e1 03             	and    cl,0x3
  405770:	24 3f                	and    al,0x3f
  405772:	c0 e1 04             	shl    cl,0x4
  405775:	88 85 24 ed ff ff    	mov    BYTE PTR [ebp-0x12dc],al
  40577b:	8a c2                	mov    al,dl
  40577d:	c0 f8 04             	sar    al,0x4
  405780:	80 e2 0f             	and    dl,0xf
  405783:	24 0f                	and    al,0xf
  405785:	c0 e2 02             	shl    dl,0x2
  405788:	0a c1                	or     al,cl
  40578a:	8a 8d 16 ed ff ff    	mov    cl,BYTE PTR [ebp-0x12ea]
  405790:	88 85 25 ed ff ff    	mov    BYTE PTR [ebp-0x12db],al
  405796:	8a c1                	mov    al,cl
  405798:	c0 f8 06             	sar    al,0x6
  40579b:	80 e1 3f             	and    cl,0x3f
  40579e:	24 03                	and    al,0x3
  4057a0:	88 8d 27 ed ff ff    	mov    BYTE PTR [ebp-0x12d9],cl
  4057a6:	0a c2                	or     al,dl
  4057a8:	b9 00 00 00 00       	mov    ecx,0x0
  4057ad:	8b 95 20 ed ff ff    	mov    edx,DWORD PTR [ebp-0x12e0]
  4057b3:	88 85 26 ed ff ff    	mov    BYTE PTR [ebp-0x12da],al
  4057b9:	b8 04 00 00 00       	mov    eax,0x4
  4057be:	2b c2                	sub    eax,edx
  4057c0:	89 85 0c ed ff ff    	mov    DWORD PTR [ebp-0x12f4],eax
  4057c6:	74 25                	je     0x4057ed
  4057c8:	8b d0                	mov    edx,eax
  4057ca:	66 0f 1f 44 00 00    	nop    WORD PTR [eax+eax*1+0x0]
  4057d0:	0f be 84 0d 24 ed ff 	movsx  eax,BYTE PTR [ebp+ecx*1-0x12dc]
  4057d7:	ff 
  4057d8:	41                   	inc    ecx
  4057d9:	8a 84 05 e0 ed ff ff 	mov    al,BYTE PTR [ebp+eax*1-0x1220]
  4057e0:	88 06                	mov    BYTE PTR [esi],al
  4057e2:	46                   	inc    esi
  4057e3:	3b ca                	cmp    ecx,edx
  4057e5:	72 e9                	jb     0x4057d0
  4057e7:	8b 95 20 ed ff ff    	mov    edx,DWORD PTR [ebp-0x12e0]
  4057ed:	85 d2                	test   edx,edx
  4057ef:	74 14                	je     0x405805
  4057f1:	52                   	push   edx
  4057f2:	6a 3d                	push   0x3d
  4057f4:	56                   	push   esi
  4057f5:	e8 36 a2 00 00       	call   0x40fa30
  4057fa:	8b 95 20 ed ff ff    	mov    edx,DWORD PTR [ebp-0x12e0]
  405800:	83 c4 0c             	add    esp,0xc
  405803:	03 f2                	add    esi,edx
  405805:	8b 8d 18 ed ff ff    	mov    ecx,DWORD PTR [ebp-0x12e8]
  40580b:	3b f9                	cmp    edi,ecx
  40580d:	0f 82 0d ff ff ff    	jb     0x405720
  405813:	c6                   	.byte 0xc6
  405814:	06                   	push   es
