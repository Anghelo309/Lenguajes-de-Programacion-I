/*
Una tienda registra las ventas de 4 vendedores durante los 7 días de la semana en una matriz de 4×7. Diseña un programa que permita:
1. Registrar todas las ventas (validando que no se ingresen montos negativos).
2. Calcular y mostrar el total vendido por cada uno de los 4 vendedores.
3. Calcular y mostrar el total vendido por la tienda en cada uno de los 7 días.
4. Determinar el monto total acumulado de ventas en toda la semana.
*/

#include <iostream>
using namespace std;

int main() {
    double ventas[4][7], totalVendedor[4]={0,0,0,0}, totalDia[7]={0,0,0,0,0,0,0};
    double totalSemana=0;
    int i, j;

    cout.setf(ios::fixed);
    cout.precision(2);

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            do {
                cout << "Venta del vendedor " << i + 1 << " en el dia "<< j + 1 << ": S/ ";
                cin>>ventas[i][j];
                if(ventas[i][j]<0)
                    cout<<"Error: El monto no puede ser negativo.\n";
            } while(ventas[i][j]<0);
        }
        cout<<"\n";
    }

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            totalVendedor[i]+=ventas[i][j];
            totalDia[j]+=ventas[i][j];
            totalSemana=totalSemana+ventas[i][j];
        }
    }

    cout<<" MATRIZ DE VENTAS (S/) \n";
    cout<<"\tD1\tD2\tD3\tD4\tD5\tD6\tD7\n";
    for(i=0;i<4;i++) {
        cout<<"V"<<i+1<<"\t";
        for(j=0;j<7;j++)
            cout<<ventas[i][j]<<"\t";
        cout<<"\n";
    }

    cout<<"\n TOTAL POR VENDEDOR \n";
    for(i=0;i<4;i++)
        cout<<"Vendedor "<<i+1<<":\tS/ "<<totalVendedor[i]<<"\n";

    cout<<"\n TOTAL POR DIA \n";
    for(j=0;j<7;j++)
        cout<<"Dia "<<j+1<<":\tS/ "<<totalDia[j]<<"\n";

    cout<<"\nTotal acumulado de la semana:\tS/ "<<totalSemana<<"\n";

    return 0;
}
