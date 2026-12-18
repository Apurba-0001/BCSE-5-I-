#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MEMORY_SIZE 65536

char memory[MEMORY_SIZE][20];

void loadTextRecord(char record[])
{
    char address[10];
    char length[10];
    char code[100];

    int startAddress;
    int i = 0;
    int loc;

    // Extract address, length and object code
    sscanf(record, "T^%[^'^']^%[^'^']^%s", address, length, code);

    startAddress = strtol(address, NULL, 16);
    loc = startAddress;

    // Store object code into memory
    while (code[i] != '\0')
    {
        char byte[3];

        byte[0] = code[i];
        byte[1] = code[i + 1];
        byte[2] = '\0';

        strcpy(memory[loc], byte);

        loc++;
        i += 2;
    }
}

int main()
{
    FILE *fp;
    char record[100];

    int executionAddress = 0;

    fp = fopen("object.txt", "r");

    if (fp == NULL)
    {
        printf("Object file not found\n");
        return 0;
    }

    printf("===== ABSOLUTE LOADER =====\n\n");

    while (fgets(record, sizeof(record), fp))
    {
        record[strcspn(record, "\n")] = '\0';

        if (record[0] == 'H')
        {
            printf("Header Record Read\n");
        }
        else if (record[0] == 'T')
        {
            printf("Loading Text Record...\n");
            loadTextRecord(record);
        }
        else if (record[0] == 'E')
        {
            char address[10];

            sscanf(record, "E^%s", address);

            executionAddress = strtol(address, NULL, 16);

            printf("\nExecution starts at address : %X\n", executionAddress);
        }
    }

    fclose(fp);

    printf("\n===== MEMORY CONTENT =====\n");

    for (int i = 0; i < MEMORY_SIZE; i++)
    {
        if (strlen(memory[i]) > 0)
        {
            printf("%04X : %s\n", i, memory[i]);
        }
    }

    return 0;
}