#include <cs50.h>
#include <stdio.h>

int main(void)
{
    string c = "#";

    int hight = 1;

    do
    {
        hight = get_int("inter hight: ");
    }
    while( hight <= 0 || hight > 8);

    for(int i = 0; i < hight; i++)
    {
        for (int h = 1;h < hight - i; h++)
        {
           printf(" ");
        }

        for (int j = i + 1; j > 0; j--)
        {
            printf("%s", c);
        }
        printf("\n");
    }
}
