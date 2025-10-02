#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "tiny-AES-c-master/aes.h"

// Function to read a hex string from a file and convert it to bytes
int hexstr_to_bytes(const char* hexstr, unsigned char* buffer, int max_len) {
    int len = 0;
    while (*hexstr && len < max_len) {
        unsigned int byte;
        if (sscanf(hexstr, "%2x", &byte) != 1) {
            break;
        }
        buffer[len++] = (unsigned char)byte;
        hexstr += 2;
        while (*hexstr == ' ' || *hexstr == '\n') hexstr++; // skip spaces/newlines
    }
    return len;
}

int main() {
    FILE *fkey = fopen("key.txt", "r");
    FILE *fmsg = fopen("ciphertext.hex", "r");

    if (!fkey || !fmsg) {
        printf("Error opening files.\n");
        return 1;
    }

    // Read key
    char key_hex[33];
    if (fgets(key_hex, sizeof(key_hex), fkey) == NULL) {
        printf("Error reading key.\n");
        return 1;
    }
    fclose(fkey);

    unsigned char key[16];
    hexstr_to_bytes(key_hex, key, 16);

    // Read ciphertext
    fseek(fmsg, 0, SEEK_END);
    long fsize = ftell(fmsg);
    fseek(fmsg, 0, SEEK_SET);

    char *cipher_hex = malloc(fsize + 1);
    fread(cipher_hex, 1, fsize, fmsg);
    cipher_hex[fsize] = 0;
    fclose(fmsg);

    unsigned char ciphertext[1024];
    int cipher_len = hexstr_to_bytes(cipher_hex, ciphertext, 1024);
    free(cipher_hex);

    // Decrypt
    struct AES_ctx ctx;
    AES_init_ctx(&ctx, key);

    unsigned char decrypted[1024];
    memcpy(decrypted, ciphertext, cipher_len);
    AES_ECB_decrypt(&ctx, decrypted);

    // Print decrypted message in hex
    printf("Decrypted message in HEX:\n");
    for (int i = 0; i < cipher_len; i++) {
        printf("%02X ", decrypted[i]);
    }
    printf("\n");

    return 0;
}

