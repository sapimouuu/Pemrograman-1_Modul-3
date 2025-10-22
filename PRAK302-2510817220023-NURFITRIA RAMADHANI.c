#include<stdio.h>

void kondisi(int nilai){
switch (nilai/10){
    case 10:
        printf("A");
        break;
    case 9:
        printf("A");
        break;
    case 8:
        printf("A");
        break;
    case 7:
        printf("B");
        break;
    case 6:
        printf("C");
        break;
    case 5:
        printf("D");
        break;        
    default:
        printf("E");        
    }
}

int main(){
int nilai;
    scanf("%d", &nilai);
    kondisi(nilai);
    return 0;
}