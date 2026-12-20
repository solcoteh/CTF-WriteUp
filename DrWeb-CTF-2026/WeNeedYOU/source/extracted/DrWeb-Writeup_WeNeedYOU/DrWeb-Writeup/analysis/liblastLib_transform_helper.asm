
apk/lib/arm64-v8a/liblastLib.so:	file format elf64-littleaarch64

Disassembly of section .text:

000000000001eea0 <.text>:
   1eef0:      	sub	sp, sp, #0xc0
   1eef4:      	stp	x29, x30, [sp, #0x70]
   1eef8:      	add	x29, sp, #0x70
   1eefc:      	stp	x26, x25, [sp, #0x80]
   1ef00:      	stp	x24, x23, [sp, #0x90]
   1ef04:      	stp	x22, x21, [sp, #0xa0]
   1ef08:      	stp	x20, x19, [sp, #0xb0]
   1ef0c:      	mrs	x25, TPIDR_EL0
   1ef10:      	mov	x21, x2
   1ef14:      	ldr	x8, [x25, #0x28]
   1ef18:      	mov	x20, x1
   1ef1c:      	mov	x23, x0
   1ef20:      	stur	x8, [x29, #-0x8]
   1ef24:      	ldp	x26, x24, [x0]
   1ef28:      	stp	xzr, xzr, [x29, #-0x20]
   1ef2c:      	stur	xzr, [x29, #-0x28]
   1ef30:      	subs	x22, x24, x26
   1ef34:      	b.eq	0x1ef80 <.text+0xe0>
   1ef38:      	tbnz	x22, #0x3f, 0x1f1c4 <.text+0x324>
   1ef3c:      	mov	x0, x22
   1ef40:      	bl	0x44120 <_Znwm@plt>
   1ef44:      	add	x8, x0, x22
   1ef48:      	mov	w1, wzr
   1ef4c:      	mov	x2, x22
   1ef50:      	stur	x0, [x29, #-0x28]
   1ef54:      	stur	x8, [x29, #-0x18]
   1ef58:      	bl	0x44130 <memset@plt>
   1ef5c:      	mov	x0, x22
   1ef60:      	bl	0x44120 <_Znwm@plt>
   1ef64:      	mov	w1, wzr
   1ef68:      	mov	x2, x22
   1ef6c:      	mov	x19, x0
   1ef70:      	bl	0x44130 <memset@plt>
   1ef74:      	cmp	x24, x26
   1ef78:      	b.ne	0x1ef8c <.text+0xec>
   1ef7c:      	b	0x1efbc <.text+0x11c>
   1ef80:      	mov	x19, xzr
   1ef84:      	cmp	x24, x26
   1ef88:      	b.eq	0x1efbc <.text+0x11c>
   1ef8c:      	mov	x8, xzr
   1ef90:      	mov	x24, x26
   1ef94:      	and	x9, x8, #0x3f
   1ef98:      	ldrb	w10, [x24, x8]
   1ef9c:      	ldrb	w9, [x21, x9]
   1efa0:      	eor	w9, w9, w10
   1efa4:      	strb	w9, [x24, x8]
   1efa8:      	add	x8, x8, #0x1
   1efac:      	ldp	x24, x9, [x23]
   1efb0:      	sub	x9, x9, x24
   1efb4:      	cmp	x9, x8
   1efb8:      	b.hi	0x1ef94 <.text+0xf4>
   1efbc:      	stp	xzr, xzr, [sp, #0x30]
   1efc0:      	str	xzr, [sp, #0x40]
   1efc4:      	stp	xzr, xzr, [sp, #0x18]
   1efc8:      	str	xzr, [sp, #0x28]
   1efcc:      	stp	xzr, xzr, [sp]
   1efd0:      	str	xzr, [sp, #0x10]
   1efd4:      	mov	w0, #0xe80              // =3712
   1efd8:      	bl	0x44120 <_Znwm@plt>
   1efdc:      	mov	w1, wzr
   1efe0:      	mov	w2, #0xe80              // =3712
   1efe4:      	mov	x21, x0
   1efe8:      	bl	0x44130 <memset@plt>
   1efec:      	mov	w0, #0xfd0              // =4048
   1eff0:      	bl	0x44120 <_Znwm@plt>
   1eff4:      	mov	w1, wzr
   1eff8:      	mov	w2, #0xfd0              // =4048
   1effc:      	mov	x22, x0
   1f000:      	bl	0x44130 <memset@plt>
   1f004:      	add	x8, sp, #0x30
   1f008:      	mov	x26, xzr
   1f00c:      	stur	x8, [x29, #-0x10]
   1f010:      	add	x1, x24, x26
   1f014:      	sub	x0, x29, #0x10
   1f018:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f01c:      	add	x26, x26, #0x1
   1f020:      	cmp	x26, #0x70
   1f024:      	b.ne	0x1f010 <.text+0x170>
   1f028:      	ldr	x8, [x23]
   1f02c:      	add	x9, sp, #0x18
   1f030:      	mov	w26, #0x1120            // =4384
   1f034:      	add	x24, x8, #0x70
   1f038:      	stur	x9, [x29, #-0x10]
   1f03c:      	sub	x0, x29, #0x10
   1f040:      	mov	x1, x24
   1f044:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f048:      	add	x24, x24, #0x1
   1f04c:      	subs	x26, x26, #0x1
   1f050:      	b.ne	0x1f03c <.text+0x19c>
   1f054:      	ldp	x8, x24, [x23]
   1f058:      	mov	w9, #0x1190             // =4496
   1f05c:      	mov	x10, sp
   1f060:      	add	x23, x8, x9
   1f064:      	stur	x10, [x29, #-0x10]
   1f068:      	cmp	x23, x24
   1f06c:      	b.eq	0x1f088 <.text+0x1e8>
   1f070:      	sub	x0, x29, #0x10
   1f074:      	mov	x1, x23
   1f078:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f07c:      	add	x23, x23, #0x1
   1f080:      	cmp	x23, x24
   1f084:      	b.ne	0x1f070 <.text+0x1d0>
   1f088:      	ldp	x23, x24, [sp, #0x30]
   1f08c:      	stur	x20, [x29, #-0x10]
   1f090:      	cmp	x23, x24
   1f094:      	b.eq	0x1f0b0 <.text+0x210>
   1f098:      	sub	x0, x29, #0x10
   1f09c:      	mov	x1, x23
   1f0a0:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f0a4:      	add	x23, x23, #0x1
   1f0a8:      	cmp	x23, x24
   1f0ac:      	b.ne	0x1f098 <.text+0x1f8>
   1f0b0:      	mov	x23, xzr
   1f0b4:      	stur	x20, [x29, #-0x10]
   1f0b8:      	add	x1, x21, x23
   1f0bc:      	sub	x0, x29, #0x10
   1f0c0:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f0c4:      	add	x23, x23, #0x1
   1f0c8:      	cmp	x23, #0xe80
   1f0cc:      	b.ne	0x1f0b8 <.text+0x218>
   1f0d0:      	ldp	x23, x24, [sp, #0x18]
   1f0d4:      	stur	x20, [x29, #-0x10]
   1f0d8:      	cmp	x23, x24
   1f0dc:      	b.eq	0x1f0f8 <.text+0x258>
   1f0e0:      	sub	x0, x29, #0x10
   1f0e4:      	mov	x1, x23
   1f0e8:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f0ec:      	add	x23, x23, #0x1
   1f0f0:      	cmp	x23, x24
   1f0f4:      	b.ne	0x1f0e0 <.text+0x240>
   1f0f8:      	mov	x23, xzr
   1f0fc:      	stur	x20, [x29, #-0x10]
   1f100:      	add	x1, x22, x23
   1f104:      	sub	x0, x29, #0x10
   1f108:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f10c:      	add	x23, x23, #0x1
   1f110:      	cmp	x23, #0xfd0
   1f114:      	b.ne	0x1f100 <.text+0x260>
   1f118:      	ldp	x23, x24, [sp]
   1f11c:      	stur	x20, [x29, #-0x10]
   1f120:      	cmp	x23, x24
   1f124:      	b.eq	0x1f140 <.text+0x2a0>
   1f128:      	sub	x0, x29, #0x10
   1f12c:      	mov	x1, x23
   1f130:      	bl	0x1fbdc <Java_com_example_myapplication_MyReceiver3_poslednyiMem+0x16c>
   1f134:      	add	x23, x23, #0x1
   1f138:      	cmp	x23, x24
   1f13c:      	b.ne	0x1f128 <.text+0x288>
   1f140:      	mov	x0, x22
   1f144:      	bl	0x44140 <_ZdlPv@plt>
   1f148:      	mov	x0, x21
   1f14c:      	bl	0x44140 <_ZdlPv@plt>
   1f150:      	ldr	x0, [sp]
   1f154:      	cbz	x0, 0x1f160 <.text+0x2c0>
   1f158:      	str	x0, [sp, #0x8]
   1f15c:      	bl	0x44140 <_ZdlPv@plt>
   1f160:      	ldr	x0, [sp, #0x18]
   1f164:      	cbz	x0, 0x1f170 <.text+0x2d0>
   1f168:      	str	x0, [sp, #0x20]
   1f16c:      	bl	0x44140 <_ZdlPv@plt>
   1f170:      	ldr	x0, [sp, #0x30]
   1f174:      	cbz	x0, 0x1f180 <.text+0x2e0>
   1f178:      	str	x0, [sp, #0x38]
   1f17c:      	bl	0x44140 <_ZdlPv@plt>
   1f180:      	cbz	x19, 0x1f18c <.text+0x2ec>
   1f184:      	mov	x0, x19
   1f188:      	bl	0x44140 <_ZdlPv@plt>
   1f18c:      	ldur	x0, [x29, #-0x28]
   1f190:      	cbz	x0, 0x1f198 <.text+0x2f8>
   1f194:      	bl	0x44140 <_ZdlPv@plt>
   1f198:      	ldr	x8, [x25, #0x28]
   1f19c:      	ldur	x9, [x29, #-0x8]
   1f1a0:      	cmp	x8, x9
   1f1a4:      	b.ne	0x1f1cc <.text+0x32c>
   1f1a8:      	ldp	x20, x19, [sp, #0xb0]
   1f1ac:      	ldp	x22, x21, [sp, #0xa0]
   1f1b0:      	ldp	x24, x23, [sp, #0x90]
   1f1b4:      	ldp	x26, x25, [sp, #0x80]
   1f1b8:      	ldp	x29, x30, [sp, #0x70]
   1f1bc:      	add	sp, sp, #0xc0
   1f1c0:      	ret
   1f1c4:      	sub	x0, x29, #0x28
   1f1c8:      	bl	0x44150 <_ZNKSt6__ndk120__vector_base_commonILb1EE20__throw_length_errorEv@plt>
   1f1cc:      	bl	0x44160 <__stack_chk_fail@plt>
   1f1d0:      	mov	x20, x0
   1f1d4:      	b	0x1f25c <.text+0x3bc>
   1f1d8:      	mov	x20, x0
   1f1dc:      	b	0x1f230 <.text+0x390>
   1f1e0:      	mov	x20, x0
   1f1e4:      	ldr	x0, [sp, #0x18]
   1f1e8:      	cbz	x0, 0x1f248 <.text+0x3a8>
   1f1ec:      	b	0x1f280 <.text+0x3e0>
   1f1f0:      	ldur	x8, [x29, #-0x28]
   1f1f4:      	mov	x20, x0
   1f1f8:      	cbz	x8, 0x1f268 <.text+0x3c8>
   1f1fc:      	mov	x0, x8
   1f200:      	stur	x8, [x29, #-0x20]
   1f204:      	b	0x1f264 <.text+0x3c4>
   1f208:      	b	0x1f224 <.text+0x384>
   1f20c:      	b	0x1f224 <.text+0x384>
   1f210:      	b	0x1f224 <.text+0x384>
   1f214:      	b	0x1f224 <.text+0x384>
   1f218:      	b	0x1f224 <.text+0x384>
   1f21c:      	b	0x1f224 <.text+0x384>
   1f220:      	b	0x1f224 <.text+0x384>
   1f224:      	mov	x20, x0
   1f228:      	mov	x0, x22
   1f22c:      	bl	0x44140 <_ZdlPv@plt>
   1f230:      	mov	x0, x21
   1f234:      	bl	0x44140 <_ZdlPv@plt>
   1f238:      	ldr	x0, [sp]
   1f23c:      	cbnz	x0, 0x1f270 <.text+0x3d0>
   1f240:      	ldr	x0, [sp, #0x18]
   1f244:      	cbnz	x0, 0x1f280 <.text+0x3e0>
   1f248:      	ldr	x0, [sp, #0x30]
   1f24c:      	cbnz	x0, 0x1f290 <.text+0x3f0>
   1f250:      	cbz	x19, 0x1f25c <.text+0x3bc>
   1f254:      	mov	x0, x19
   1f258:      	bl	0x44140 <_ZdlPv@plt>
   1f25c:      	ldur	x0, [x29, #-0x28]
   1f260:      	cbz	x0, 0x1f268 <.text+0x3c8>
   1f264:      	bl	0x44140 <_ZdlPv@plt>
   1f268:      	mov	x0, x20
   1f26c:      	bl	0x404a0 <__emutls_get_address+0x628>
   1f270:      	str	x0, [sp, #0x8]
   1f274:      	bl	0x44140 <_ZdlPv@plt>
   1f278:      	ldr	x0, [sp, #0x18]
   1f27c:      	cbz	x0, 0x1f248 <.text+0x3a8>
   1f280:      	str	x0, [sp, #0x20]
   1f284:      	bl	0x44140 <_ZdlPv@plt>
   1f288:      	ldr	x0, [sp, #0x30]
   1f28c:      	cbz	x0, 0x1f250 <.text+0x3b0>
   1f290:      	str	x0, [sp, #0x38]
   1f294:      	bl	0x44140 <_ZdlPv@plt>
   1f298:      	cbnz	x19, 0x1f254 <.text+0x3b4>
   1f29c:      	b	0x1f25c <.text+0x3bc>
