#include <cs50.h>
#include <stdio.h>

int x;
 int y;
 int z;
void triangle(void);
int main(void)
{
    do
{
 x = get_int("give the first length: \n");
y= get_int("give the second length: \n");
 z = get_int("give the third length: \n");
}while(x <0 && y <0 && z<0);
 triangle();


}
void triangle(void)
{
    if(x+y>z && x+z>y && z+y>x)
    {
        printf(" this is valid triangle:  ");
    }
    else
    {
        printf("non valid triangle: \n");
    }
}
