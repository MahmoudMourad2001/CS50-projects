#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // TODO: Prompt for start size
int start;
do{
    start =get_int("what's your start number: ");
}while(start>9);
    // TODO: Prompt for end size
int end;
do{
    end =get_int("whet is your end number: ")
}while (end < start);
    // TODO: Calculate number of years until we reach threshold
int year =0;
do{
start= start/12;
year++

}while(start!=end);
    // TODO: Print number of years
    printf(" the year :%i \n",year );
}
