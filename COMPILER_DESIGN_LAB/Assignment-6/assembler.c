#include<stdio.h>
#include<string.h>
#include<stdlib.h>
struct MNT
{
    char macroName[20];
    int mdtPointer;
}mnt;
char MDT[20][100];
int mdtCount=0;
int reg[26]={0};    // Registers A-Z
void executeInstruction(char inst[])
{
    char opcode[20];
    char operand[20];
    int value;
    // Parse instruction like: ADD A, =1
    sscanf(inst,"%s %[^,], =%d",opcode,operand,&value);
    int r=operand[0]-'A';
    if(strcmp(opcode,"MOV")==0)
    {
        reg[r]=value;
    }
    else if(strcmp(opcode,"ADD")==0)
    {
        reg[r]+=value;
    }
    else if(strcmp(opcode,"SUB")==0)
    {
        reg[r]-=value;
    }
    else if(strcmp(opcode,"MUL")==0)
    {
        reg[r]*=value;
    }
    else if(strcmp(opcode,"DIV")==0)
    {
        if(value!=0)
            reg[r]/=value;
    }
    printf("Executing : %-12s --> %c = %d\n",inst,operand[0],reg[r]);
}
int main()
{
    FILE *fp;
    char line[100];
    char opcode[20];
    char operand[20];
    char formal[20];
    char actual[20];
    fp=fopen("input.txt","r");
    if(fp==NULL)
    {
        printf("File not found");
        return 0;
    }
    printf("\n===== SINGLE PASS MACRO PROCESSOR =====\n\n");
    while(fgets(line,sizeof(line),fp))
    {
        line[strcspn(line,"\n")]='\0';
        if(strcmp(line,"MACRO")==0)
        {
            fgets(line,sizeof(line),fp);
            line[strcspn(line,"\n")]='\0';
            sscanf(line,"%s %s",mnt.macroName,formal);
            mnt.mdtPointer=0;
            strcpy(MDT[mdtCount++],line);
            while(1)
            {
                fgets(line,sizeof(line),fp);
                line[strcspn(line,"\n")]='\0';
                strcpy(MDT[mdtCount++],line);
                if(strcmp(line,"MEND")==0)
                    break;
            }
        }
        else
        {
            sscanf(line,"%s %s",opcode,operand);
            if(strcmp(opcode,"START")==0)
            {
                printf("START\n");
                // Initial value
                reg['A'-'A']=5;
                printf("Initial A = %d\n\n",reg[0]);
            }
            else if(strcmp(opcode,"STOP")==0)
            {
                printf("\nSTOP\n");
            }
            else if(strcmp(opcode,mnt.macroName)==0)
            {
                strcpy(actual,operand);
                printf("Macro Call : %s %s\n",opcode,actual);
                int ptr=mnt.mdtPointer+1;
                while(strcmp(MDT[ptr],"MEND")!=0)
                {
                    char expanded[100];
                    strcpy(expanded,MDT[ptr]);
                    char *p=strstr(expanded,formal);
                    if(p!=NULL)
                    {
                        char temp[100];
                        *p='\0';
                        strcpy(temp,expanded);
                        strcat(temp,actual);
                        strcat(temp,p+strlen(formal));
                        strcpy(expanded,temp);
                    }
                    printf("Expanded : %s\n",expanded);
                    executeInstruction(expanded);
                    ptr++;
                }
            }
            else
            {
                executeInstruction(line);
            }
        }
    }
    fclose(fp);
    printf("\n\n===== MNT =====\n");
    printf("------------------------\n");
    printf("Macro Name\tMDT Pointer\n");
    printf("%s\t\t%d\n",mnt.macroName,mnt.mdtPointer);
    printf("\n===== MDT =====\n");
    printf("------------------------\n");
    for(int i=0;i<mdtCount;i++)
    {
        printf("%d\t%s\n",i,MDT[i]);
    }
    printf("\nFinal Value of Registers\n");
    printf("------------------------\n");
    for(int i=0;i<4;i++)
        printf("%c = %d\n",'A'+i,reg[i]);
    return 0;
}