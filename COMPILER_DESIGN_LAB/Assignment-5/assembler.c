#include <stdio.h>
#include <string.h>
#include <stdlib.h>

struct symtab
{
    char symbol[20];
    int address;
} s[50];

int main()
{
    char label[20], opcode[20], operand[20];
    int locctr = 1000;
    int i = 0, j, found;

    FILE *fp;

    fp = fopen("input.txt", "r");

    if(fp == NULL)
    {
        printf("Input file not found\n");
        return 0;
    }

    printf("Address\tObject Code\n");
    printf("------------------------\n");

    while(fscanf(fp, "%s%s%s", label, opcode, operand) != EOF)
    {
        if(strcmp(opcode, "START") == 0)
        {
            locctr = atoi(operand);
            printf("%d\tSTART\n", locctr);
            continue;
        }

        if(strcmp(opcode, "END") == 0)
            break;

        /* Insert label into symbol table */
        if(strcmp(label, "-") != 0)
        {
            found = 0;

            for(j = 0; j < i; j++)
            {
                if(strcmp(s[j].symbol, label) == 0)
                {
                    found = 1;
                    break;
                }
            }

            if(found == 0)
            {
                strcpy(s[i].symbol, label);
                s[i].address = locctr;
                i++;
            }
        }

        /* Generate object code */
        if(strcmp(opcode, "LDA") == 0)
            printf("%d\t00 %s\n", locctr, operand);

        else if(strcmp(opcode, "ADD") == 0)
            printf("%d\t18 %s\n", locctr, operand);

        else if(strcmp(opcode, "STA") == 0)
            printf("%d\t0C %s\n", locctr, operand);

        else if(strcmp(opcode, "WORD") == 0)
            printf("%d\t%06d\n", locctr, atoi(operand));

        else if(strcmp(opcode, "RESW") == 0)
            printf("%d\tNo Object Code\n", locctr);

        else if(strcmp(opcode, "RESB") == 0)
            printf("%d\tNo Object Code\n", locctr);

        locctr += 3;
    }

    fclose(fp);

    printf("\nSymbol Table\n");
    printf("----------------\n");

    for(j = 0; j < i; j++)
        printf("%s\t%d\n", s[j].symbol, s[j].address);

    return 0;
}