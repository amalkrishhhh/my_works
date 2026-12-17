#include <stdio.h>

int main()
{
    int n, i;
    float num, sum = 0, average;

    printf("Enter the number of values: ");
    scanf("%d", &n);

    for(i = 1; i <= n; i++)
    {
        printf("Enter number %d: ", i);
        scanf("%f", &num);

        sum = sum + num;
    }

    average = sum / n;

    printf("\nSum = %.2f", sum);
    printf("\nAverage = %.2f", average);

    return 0;
}
