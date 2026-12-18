#include <stdio.h> 
#include <stdlib.h> 
#include <string.h> 
struct symtab 
{ 
 char label[20];  
 int address; 
} s[50]; 
int main() 
{ 
 FILE *fp1, *fp2, *fp3; 
 char label[20], opcode[20], operand[20]; 
 int locctr, start, length; 
 int i = 0, found; 
 fp1 = fopen("input.txt", "r"); 
 fp2 = fopen("intermediate.txt", "w"); 
 fp3 = fopen("symtab.txt", "w"); 
 if(fp1 == NULL) 
 { 
 printf("Input file not found."); 
 return 0; 
 } 
 fscanf(fp1,"%s%s%s",label,opcode,operand); 
 if(strcmp(opcode,"START")==0) 
 { 
 start = atoi(operand); 
 locctr = start; 
 fprintf(fp2,"%d\t%s\t%s\t%s\n",locctr,label,opcode,operand); 
 fscanf(fp1,"%s%s%s",label,opcode,operand); 
 } 
 else 
 { 
 locctr = 0; 
 } 
 while(strcmp(opcode,"END")!=0) 
 { 
 if(strcmp(label,"-")!=0) 
 { 
 found = 0; 
 for(int j=0;j<i;j++) 
 { 
 if(strcmp(s[j].label,label)==0) 
 { 
 found = 1; 
 printf("Duplicate Symbol\n"); 
 break; 
 } 
 } 
 if(found==0) 
 { 
 strcpy(s[i].label,label); 
 s[i].address=locctr; 
 i++; 
 } 
 } 
 fprintf(fp2,"%d\t%s\t%s\t%s\n",locctr,label,opcode,operand); 
 if(strcmp(opcode,"WORD")==0) 
 locctr += 3; 
 else if(strcmp(opcode,"RESW")==0) 
 locctr += (3*atoi(operand)); 
 else if(strcmp(opcode,"RESB")==0) 
 locctr += atoi(operand); 
 else if(strcmp(opcode,"BYTE")==0) 
 { 
 if(operand[0]=='C') 
 locctr += strlen(operand)-3; 
 else if(operand[0]=='X') 
 locctr += (strlen(operand)-3)/2; 
 } 
 else 
 locctr += 3; 
 fscanf(fp1,"%s%s%s",label,opcode,operand); 
 } 
 fprintf(fp2,"%d\t%s\t%s\t%s\n",locctr,label,opcode,operand); 
 length = locctr - start; 
 printf("\nSYMBOL TABLE\n"); 
 printf("---------------------\n"); 
 for(int j=0;j<i;j++) 
 { 
 fprintf(fp3,"%s\t%d\n",s[j].label,s[j].address); 
 printf("%s\t%d\n",s[j].label,s[j].address); 
 } 
 printf("\nProgram Length = %d\n",length); 
 fclose(fp1); 
 fclose(fp2); 
 fclose(fp3); 
 return 0; 
} 