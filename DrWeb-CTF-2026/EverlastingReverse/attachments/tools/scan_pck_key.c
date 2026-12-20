/*
 * Find the Godot AES-256 PCK-directory key by known-plaintext validation.
 * Build: gcc -O3 -Wno-deprecated-declarations scan_pck_key.c -lcrypto -o scan_pck_key
 * Run:   ./scan_pck_key unpacked.bin game.pck
 *
 * For a 12-byte CFB IV, the first plaintext block is C0 XOR AES-256(key, IV).
 * The decrypted directory begins with a u32 file count followed by "res://".
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <openssl/aes.h>

int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "usage: %s unpacked.bin game.pck\n", argv[0]);
        return 2;
    }
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror(argv[1]); return 2; }
    fseek(f, 0, SEEK_END);
    size_t n = (size_t)ftell(f);
    rewind(f);
    unsigned char *image = (unsigned char *)malloc(n);
    if (!image || fread(image, 1, n, f) != n) { perror("read image"); return 2; }
    fclose(f);

    unsigned char hdr[0x9c] = {0};
    f = fopen(argv[2], "rb");
    if (!f) { perror(argv[2]); return 2; }
    if (fread(hdr, 1, sizeof(hdr), f) != sizeof(hdr)) { perror("read pck header"); return 2; }
    fclose(f);

    /* Godot PCK v2: IV at 0x7c, first ciphertext block at 0x8c. */
    unsigned char iv[16], c0[16], stream[16], plain[16];
    memcpy(iv, hdr + 0x7c, 16);
    memcpy(c0, hdr + 0x8c, 16);

    AES_KEY aes;
    unsigned long hits = 0;
    for (size_t i = 0; i + 32 <= n; ++i) {
        if (AES_set_encrypt_key(image + i, 256, &aes) != 0) continue;
        AES_encrypt(iv, stream, &aes);
        for (int j = 0; j < 16; ++j) plain[j] = c0[j] ^ stream[j];
        uint32_t path_len = (uint32_t)plain[0] |
                            ((uint32_t)plain[1] << 8) |
                            ((uint32_t)plain[2] << 16) |
                            ((uint32_t)plain[3] << 24);
        if (path_len >= 6 && path_len <= 512 && memcmp(plain + 4, "res://", 6) == 0) {
            printf("HIT offset=0x%zx len=%u key=", i, path_len);
            for (int j = 0; j < 32; ++j) printf("%02x", image[i + j]);
            printf(" first_plain=");
            for (int j = 0; j < 16; ++j) printf("%02x", plain[j]);
            printf("\n");
            ++hits;
        }
    }
    fprintf(stderr, "hits=%lu\n", hits);
    free(image);
    return hits == 1 ? 0 : 1;
}
