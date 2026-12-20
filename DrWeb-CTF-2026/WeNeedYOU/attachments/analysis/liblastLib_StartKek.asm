
apk/lib/arm64-v8a/liblastLib.so:	file format elf64-littleaarch64

Disassembly of section .text:

000000000001f2a0 <Java_com_example_myapplication_MyReceiver3_StartKek>:
   1f2a0:      	sub	sp, sp, #0x90
   1f2a4:      	stp	x29, x30, [sp, #0x40]
   1f2a8:      	add	x29, sp, #0x40
   1f2ac:      	str	x25, [sp, #0x50]
   1f2b0:      	stp	x24, x23, [sp, #0x60]
   1f2b4:      	stp	x22, x21, [sp, #0x70]
   1f2b8:      	stp	x20, x19, [sp, #0x80]
   1f2bc:      	mrs	x24, TPIDR_EL0
   1f2c0:      	mov	x22, x2
   1f2c4:      	ldr	x8, [x24, #0x28]
   1f2c8:      	mov	x21, x1
   1f2cc:      	mov	x1, x2
   1f2d0:      	mov	x2, xzr
   1f2d4:      	mov	x19, x0
   1f2d8:      	stur	x8, [x29, #-0x8]
   1f2dc:      	ldr	x8, [x0]
   1f2e0:      	ldr	x8, [x8, #0x5c0]
   1f2e4:      	blr	x8
   1f2e8:      	ldr	x8, [x19]
   1f2ec:      	mov	x20, x0
   1f2f0:      	mov	x0, x19
   1f2f4:      	mov	x1, x22
   1f2f8:      	ldr	x8, [x8, #0x558]
   1f2fc:      	blr	x8
   1f300:      	ldr	x8, [x19]
   1f304:      	mov	w1, w0
   1f308:      	mov	x0, x19
   1f30c:      	ldr	x8, [x8, #0x580]
   1f310:      	blr	x8
   1f314:      	ldr	x8, [x19]
   1f318:      	mov	x0, x19
   1f31c:      	mov	x1, x21
   1f320:      	ldr	x8, [x8, #0xf8]
   1f324:      	blr	x8
   1f328:      	cbz	x0, 0x1f4f4 <Java_com_example_myapplication_MyReceiver3_StartKek+0x254>
   1f32c:      	ldr	x8, [x19]
   1f330:      	adrp	x2, 0x15000
   1f334:      	adrp	x3, 0x15000
   1f338:      	mov	x1, x0
   1f33c:      	add	x2, x2, #0x277
   1f340:      	add	x3, x3, #0x6bf
   1f344:      	ldr	x8, [x8, #0x2f0]
   1f348:      	mov	x0, x19
   1f34c:      	blr	x8
   1f350:      	cbz	x0, 0x1f508 <Java_com_example_myapplication_MyReceiver3_StartKek+0x268>
   1f354:      	ldr	x8, [x19]
   1f358:      	mov	x2, x0
   1f35c:      	mov	x0, x19
   1f360:      	mov	x1, x21
   1f364:      	ldr	x8, [x8, #0x2f8]
   1f368:      	blr	x8
   1f36c:      	cbz	x0, 0x1f51c <Java_com_example_myapplication_MyReceiver3_StartKek+0x27c>
   1f370:      	ldr	x8, [x19]
   1f374:      	mov	x21, x0
   1f378:      	mov	x0, x19
   1f37c:      	mov	x1, x21
   1f380:      	ldr	x8, [x8, #0xf8]
   1f384:      	blr	x8
   1f388:      	cbz	x0, 0x1f530 <Java_com_example_myapplication_MyReceiver3_StartKek+0x290>
   1f38c:      	ldr	x8, [x19]
   1f390:      	adrp	x2, 0x15000
   1f394:      	adrp	x3, 0x15000
   1f398:      	mov	x1, x0
   1f39c:      	add	x2, x2, #0x573
   1f3a0:      	add	x3, x3, #0x2dc
   1f3a4:      	ldr	x8, [x8, #0x108]
   1f3a8:      	mov	x0, x19
   1f3ac:      	blr	x8
   1f3b0:      	cbz	x0, 0x1f544 <Java_com_example_myapplication_MyReceiver3_StartKek+0x2a4>
   1f3b4:      	mov	x2, x0
   1f3b8:      	mov	x0, x19
   1f3bc:      	mov	x1, x21
   1f3c0:      	bl	0x1f5d8 <Java_com_example_myapplication_MyReceiver3_StartKek+0x338>
   1f3c4:      	cbz	x0, 0x1f558 <Java_com_example_myapplication_MyReceiver3_StartKek+0x2b8>
   1f3c8:      	mov	x1, x0
   1f3cc:      	mov	x0, x19
   1f3d0:      	bl	0x44170 <AAssetManager_fromJava@plt>
   1f3d4:      	cbz	x0, 0x1f56c <Java_com_example_myapplication_MyReceiver3_StartKek+0x2cc>
   1f3d8:      	adrp	x1, 0x15000
   1f3dc:      	mov	w2, #0x3                // =3
   1f3e0:      	add	x1, x1, #0xbfa
   1f3e4:      	bl	0x44180 <AAssetManager_open@plt>
   1f3e8:      	mov	x22, x0
   1f3ec:      	bl	0x44190 <AAsset_getLength@plt>
   1f3f0:      	mov	x23, x0
   1f3f4:      	stp	xzr, xzr, [sp, #0x20]
   1f3f8:      	str	xzr, [sp, #0x30]
   1f3fc:      	cbz	x0, 0x1f430 <Java_com_example_myapplication_MyReceiver3_StartKek+0x190>
   1f400:      	tbnz	x23, #0x3f, 0x1f588 <Java_com_example_myapplication_MyReceiver3_StartKek+0x2e8>
   1f404:      	mov	x0, x23
   1f408:      	bl	0x44120 <_Znwm@plt>
   1f40c:      	add	x25, x0, x23
   1f410:      	mov	w1, wzr
   1f414:      	mov	x2, x23
   1f418:      	mov	x21, x0
   1f41c:      	str	x0, [sp, #0x20]
   1f420:      	str	x25, [sp, #0x30]
   1f424:      	bl	0x44130 <memset@plt>
   1f428:      	str	x25, [sp, #0x28]
   1f42c:      	b	0x1f434 <Java_com_example_myapplication_MyReceiver3_StartKek+0x194>
   1f430:      	mov	x21, xzr
   1f434:      	stp	xzr, xzr, [sp, #0x8]
   1f438:      	str	xzr, [sp, #0x18]
   1f43c:      	mov	x0, x22
   1f440:      	mov	x1, x21
   1f444:      	mov	x2, x23
   1f448:      	bl	0x441a0 <AAsset_read@plt>
   1f44c:      	mov	x0, x22
   1f450:      	bl	0x441b0 <AAsset_close@plt>
   1f454:      	add	x0, sp, #0x20
   1f458:      	add	x1, sp, #0x8
   1f45c:      	mov	x2, x20
   1f460:      	bl	0x1eef0 <.text+0x50>
   1f464:      	ldr	w8, [sp, #0x10]
   1f468:      	ldr	w9, [sp, #0x8]
   1f46c:      	ldr	x10, [x19]
   1f470:      	sub	w1, w8, w9
   1f474:      	ldr	x8, [x10, #0x580]
   1f478:      	mov	x0, x19
   1f47c:      	blr	x8
   1f480:      	ldr	x4, [sp, #0x8]
   1f484:      	mov	x20, x0
   1f488:      	ldr	w8, [sp, #0x10]
   1f48c:      	ldr	x9, [x19]
   1f490:      	sub	w3, w8, w4
   1f494:      	ldr	x8, [x9, #0x680]
   1f498:      	mov	x0, x19
   1f49c:      	mov	x1, x20
   1f4a0:      	mov	w2, wzr
   1f4a4:      	blr	x8
   1f4a8:      	ldr	x0, [sp, #0x8]
   1f4ac:      	cbz	x0, 0x1f4b8 <Java_com_example_myapplication_MyReceiver3_StartKek+0x218>
   1f4b0:      	str	x0, [sp, #0x10]
   1f4b4:      	bl	0x44140 <_ZdlPv@plt>
   1f4b8:      	cbz	x21, 0x1f4c4 <Java_com_example_myapplication_MyReceiver3_StartKek+0x224>
   1f4bc:      	mov	x0, x21
   1f4c0:      	bl	0x44140 <_ZdlPv@plt>
   1f4c4:      	ldr	x8, [x24, #0x28]
   1f4c8:      	ldur	x9, [x29, #-0x8]
   1f4cc:      	cmp	x8, x9
   1f4d0:      	b.ne	0x1f590 <Java_com_example_myapplication_MyReceiver3_StartKek+0x2f0>
   1f4d4:      	mov	x0, x20
   1f4d8:      	ldr	x25, [sp, #0x50]
   1f4dc:      	ldp	x20, x19, [sp, #0x80]
   1f4e0:      	ldp	x22, x21, [sp, #0x70]
   1f4e4:      	ldp	x24, x23, [sp, #0x60]
   1f4e8:      	ldp	x29, x30, [sp, #0x40]
   1f4ec:      	add	sp, sp, #0x90
   1f4f0:      	ret
   1f4f4:      	adrp	x1, 0x14000
   1f4f8:      	adrp	x2, 0x15000
   1f4fc:      	add	x1, x1, #0xc67
   1f500:      	add	x2, x2, #0xa94
   1f504:      	b	0x1f57c <Java_com_example_myapplication_MyReceiver3_StartKek+0x2dc>
   1f508:      	adrp	x1, 0x14000
   1f50c:      	adrp	x2, 0x15000
   1f510:      	add	x1, x1, #0xc67
   1f514:      	add	x2, x2, #0x14b
   1f518:      	b	0x1f57c <Java_com_example_myapplication_MyReceiver3_StartKek+0x2dc>
   1f51c:      	adrp	x1, 0x14000
   1f520:      	adrp	x2, 0x14000
   1f524:      	add	x1, x1, #0xc67
   1f528:      	add	x2, x2, #0xa01
   1f52c:      	b	0x1f57c <Java_com_example_myapplication_MyReceiver3_StartKek+0x2dc>
   1f530:      	adrp	x1, 0x14000
   1f534:      	adrp	x2, 0x14000
   1f538:      	add	x1, x1, #0xc67
   1f53c:      	add	x2, x2, #0x96b
   1f540:      	b	0x1f57c <Java_com_example_myapplication_MyReceiver3_StartKek+0x2dc>
   1f544:      	adrp	x1, 0x14000
   1f548:      	adrp	x2, 0x15000
   1f54c:      	add	x1, x1, #0xc67
   1f550:      	add	x2, x2, #0x7
   1f554:      	b	0x1f57c <Java_com_example_myapplication_MyReceiver3_StartKek+0x2dc>
   1f558:      	adrp	x1, 0x14000
   1f55c:      	adrp	x2, 0x15000
   1f560:      	add	x1, x1, #0xc67
   1f564:      	add	x2, x2, #0x953
   1f568:      	b	0x1f57c <Java_com_example_myapplication_MyReceiver3_StartKek+0x2dc>
   1f56c:      	adrp	x1, 0x14000
   1f570:      	adrp	x2, 0x15000
   1f574:      	add	x1, x1, #0xc67
   1f578:      	add	x2, x2, #0x496
   1f57c:      	mov	w0, #0x6                // =6
   1f580:      	bl	0x441c0 <__android_log_print@plt>
   1f584:      	bl	0x441d0 <__cxa_rethrow@plt>
   1f588:      	add	x0, sp, #0x20
   1f58c:      	bl	0x44150 <_ZNKSt6__ndk120__vector_base_commonILb1EE20__throw_length_errorEv@plt>
   1f590:      	bl	0x44160 <__stack_chk_fail@plt>
   1f594:      	b	0x1f5b0 <Java_com_example_myapplication_MyReceiver3_StartKek+0x310>
   1f598:      	b	0x1f5b0 <Java_com_example_myapplication_MyReceiver3_StartKek+0x310>
   1f59c:      	ldr	x21, [sp, #0x20]
   1f5a0:      	mov	x19, x0
   1f5a4:      	cbz	x21, 0x1f5d0 <Java_com_example_myapplication_MyReceiver3_StartKek+0x330>
   1f5a8:      	str	x21, [sp, #0x28]
   1f5ac:      	b	0x1f5c8 <Java_com_example_myapplication_MyReceiver3_StartKek+0x328>
   1f5b0:      	mov	x19, x0
   1f5b4:      	ldr	x0, [sp, #0x8]
   1f5b8:      	cbz	x0, 0x1f5c4 <Java_com_example_myapplication_MyReceiver3_StartKek+0x324>
   1f5bc:      	str	x0, [sp, #0x10]
   1f5c0:      	bl	0x44140 <_ZdlPv@plt>
   1f5c4:      	cbz	x21, 0x1f5d0 <Java_com_example_myapplication_MyReceiver3_StartKek+0x330>
   1f5c8:      	mov	x0, x21
   1f5cc:      	bl	0x44140 <_ZdlPv@plt>
   1f5d0:      	mov	x0, x19
   1f5d4:      	bl	0x404a0 <__emutls_get_address+0x628>
   1f5d8:      	sub	sp, sp, #0x120
   1f5dc:      	stp	x29, x30, [sp, #0x100]
   1f5e0:      	add	x29, sp, #0x100
   1f5e4:      	stp	x28, x19, [sp, #0x110]
   1f5e8:      	stp	x3, x4, [x29, #-0x78]
   1f5ec:      	sub	x9, x29, #0x78
   1f5f0:      	stp	x5, x6, [x29, #-0x68]
   1f5f4:      	mov	x11, #-0x28             // =-40
   1f5f8:      	stur	x7, [x29, #-0x58]
   1f5fc:      	mov	x12, sp
   1f600:      	stp	q0, q1, [sp]
   1f604:      	add	x9, x9, #0x28
   1f608:      	stp	q2, q3, [sp, #0x20]
   1f60c:      	movk	x11, #0xff80, lsl #32
   1f610:      	stp	q4, q5, [sp, #0x40]
   1f614:      	add	x12, x12, #0x80
   1f618:      	stp	q6, q7, [sp, #0x60]
   1f61c:      	mrs	x19, TPIDR_EL0
   1f620:      	ldr	x8, [x19, #0x28]
   1f624:      	sub	x10, x29, #0x28
   1f628:      	sub	x3, x29, #0x50
   1f62c:      	stur	x8, [x29, #-0x8]
   1f630:      	add	x8, x29, #0x20
   1f634:      	stp	x12, x11, [x29, #-0x18]
   1f638:      	stp	x8, x9, [x29, #-0x28]
   1f63c:      	ldr	x8, [x0]
   1f640:      	ldp	q0, q1, [x10]
   1f644:      	ldr	x8, [x8, #0x118]
   1f648:      	stp	q0, q1, [x29, #-0x50]
   1f64c:      	blr	x8
   1f650:      	ldr	x8, [x19, #0x28]
   1f654:      	ldur	x9, [x29, #-0x8]
   1f658:      	cmp	x8, x9
   1f65c:      	b.ne	0x1f670 <Java_com_example_myapplication_MyReceiver3_StartKek+0x3d0>
   1f660:      	ldp	x28, x19, [sp, #0x110]
   1f664:      	ldp	x29, x30, [sp, #0x100]
   1f668:      	add	sp, sp, #0x120
   1f66c:      	ret
   1f670:      	bl	0x44160 <__stack_chk_fail@plt>
   1f674:      	stp	x29, x30, [sp, #-0x30]!
   1f678:      	str	x21, [sp, #0x10]
   1f67c:      	mov	x29, sp
   1f680:      	stp	x20, x19, [sp, #0x20]
   1f684:      	mov	x20, x0
   1f688:      	mov	w0, #0x27               // =39
   1f68c:      	bl	0x441e0 <malloc@plt>
   1f690:      	cbz	x0, 0x1f708 <Java_com_example_myapplication_MyReceiver3_StartKek+0x468>
   1f694:      	adrp	x8, 0x14000
   1f698:      	adrp	x9, 0x14000
   1f69c:      	mov	w10, #0xabc0            // =43968
   1f6a0:      	mov	w11, #0x78d8            // =30936
   1f6a4:      	movk	w10, #0x223e, lsl #16
   1f6a8:      	strb	wzr, [x0, #0x26]
   1f6ac:      	ldr	q0, [x8, #0x7f0]
   1f6b0:      	mov	x19, x0
   1f6b4:      	ldr	q1, [x9, #0x810]
   1f6b8:      	strh	w11, [x0, #0x24]
   1f6bc:      	ldr	x8, [x20]
   1f6c0:      	str	w10, [x0, #0x20]
   1f6c4:      	mov	w1, #0x27               // =39
   1f6c8:      	stp	q0, q1, [x0]
   1f6cc:      	mov	x0, x20
   1f6d0:      	ldr	x8, [x8, #0x580]
   1f6d4:      	blr	x8
   1f6d8:      	ldr	x8, [x20]
   1f6dc:      	mov	x21, x0
   1f6e0:      	mov	x0, x20
   1f6e4:      	mov	x1, x21
   1f6e8:      	mov	w2, wzr
   1f6ec:      	mov	w3, #0x27               // =39
   1f6f0:      	ldr	x8, [x8, #0x680]
   1f6f4:      	mov	x4, x19
   1f6f8:      	blr	x8
   1f6fc:      	mov	x0, x19
   1f700:      	bl	0x441f0 <free@plt>
   1f704:      	b	0x1f70c <Java_com_example_myapplication_MyReceiver3_StartKek+0x46c>
   1f708:      	mov	x21, xzr
   1f70c:      	ldp	x20, x19, [sp, #0x20]
   1f710:      	mov	x0, x21
   1f714:      	ldr	x21, [sp, #0x10]
   1f718:      	ldp	x29, x30, [sp], #0x30
   1f71c:      	ret
