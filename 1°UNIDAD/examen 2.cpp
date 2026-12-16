//// Calcular el factorial de un número entero n
#include <iostream>
using namespace std;

int main()
{
    int i, n;
    long long factorial;
    char respuesta;

    do {
        cout<<"Que numero desea calcular el factorial: ";
        cin>>n;

        if(n<0)
            cout << "ERROR: el numero ingresado debe ser mayor o igual a cero" << endl;
        else{
            factorial = 1;
            for (i = 1; i <= n; i++)
                factorial *= i;
            cout<<"El factorial de "<< n << " es: " << factorial << endl;
        }

        cout << "Desea calcular otro factorial (s/n): ";
        cin>>respuesta;
    } while (respuesta == 's' || respuesta == 'S');

    return 0;
}