#include <cs50.h>
#include <stdio.h>

int main(void)
{
   string c = "#";
    int hight;
    do
    {
        hight = get_int("your hight : \n");
    }
    while (hight <= 0 || hight > 8);
    for (int i = 0; i < hight; i++)
    {
        for (int j = hight - i; j > 1; j--)
        {
           printf(" ");
        }
        for (int k = 0; k < i+1; k++)
        {
          printf("%s", c);
        }
        printf("  ");
        for (int k = 0; k < i + 1; k++)
        {
          printf( "%s" ,c);
        }
         printf("\n");
    }
}

