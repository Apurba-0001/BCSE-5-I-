#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct symtab
{
    char symbol[20];
    int address;
} s[50];

int main()
{
    FILE *fp1, *fp2;
    char address[10], label[20], opcode[20], operand[20];
    int i = 0, j, value;

    fp1 = fopen("intermediate.txt", "r");
    fp2 = fopen("symtab.txt", "r");

    if (fp1 == NULL || fp2 == NULL)
    {
        printf("File not found\n");
        return 0;
    }

    while (fscanf(fp2, "%s%d", s[i].symbol, &s[i].address) != EOF)
    {
        i++;
    }

    printf("\nAddress\tObject Code\n");
    printf("---------------------------\n");

    while (fscanf(fp1, "%s%s%s%s", address, label, opcode, operand) != EOF)
    {
        if (strcmp(opcode, "START") == 0)
        {
            printf("%s\t-\n", address);
        }
        else if (strcmp(opcode, "LDA") == 0)
        {
            for (j = 0; j < i; j++)
            {
                if (strcmp(s[j].symbol, operand) == 0)
                {
                    printf("%s\t00%04d\n", address, s[j].address);
                    break;
                }
            }
        }
        else if (strcmp(opcode, "ADD") == 0)
        {
            for (j = 0; j < i; j++)
            {
                if (strcmp(s[j].symbol, operand) == 0)
                {
                    printf("%s\t18%04d\n", address, s[j].address);
                    break;
                }
            }
        }
        else if (strcmp(opcode, "STA") == 0)
        {
            for (j = 0; j < i; j++)
            {
                if (strcmp(s[j].symbol, operand) == 0)
                {
                    printf("%s\t0C%04d\n", address, s[j].address);
                    break;
                }
            }
        }
        else if (strcmp(opcode, "WORD") == 0)
        {
            value = atoi(operand);
            printf("%s\t%06d\n", address, value);
        }
        else if (strcmp(opcode, "RESW") == 0 || strcmp(opcode, "RESB") == 0)
        {
            printf("%s\tNo Object Code\n", address);
        }
        else if (strcmp(opcode, "END") == 0)
        {
            printf("%s\tEnd of Program\n", address);
        }
        else
        {
            printf("%s\tInvalid Opcode\n", address);
        }
    }

    fclose(fp1);
    fclose(fp2);

    return 0;
}