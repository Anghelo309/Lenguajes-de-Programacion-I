/*
Desarrolla un programa que permita gestionar 
las notas de un grupo de NNN estudiantes en un vector de tamaño NNN (donde NNN es ingresado por el usuario y debe ser entre 1 y 30).
• Llena el vector con las notas finales (valores entre 0 y 20).
• Calcula el promedio general del grupo.
• Determina la nota más alta y la nota más baja registrada.
• Cuenta cuántos alumnos están Aprobados (≥10.5) y cuántos Desaprobados.
*/

#include <iostream>
using namespace std;

int main() {
    int n, i, aprobados=0, desaprobados=0;
    double notas[30], suma=0, promedio, mayor, menor;

    cout.setf(ios::fixed);
    cout.precision(2);

    do {
        cout << "\nIngrese la cantidad de estudiantes (1-30): "; cin >> n;
        if(n<1 || n>30)
            cout << "Error: N debe estar entre 1 y 30.\n";
    } while(n<1 || n>30);

    cout<<"\n";

    for(i=0;i<n;i++) {
        do {
            cout<<"Nota del estudiante "<<i+1<<": ";
            cin>>notas[i];
            if(notas[i]<0 || notas[i]>20)
                cout<<"Error: la nota debe estar entre 0 y 20.\n";
        } while(notas[i]<0 || notas[i]>20);
    }

    mayor=notas[0];
    menor=notas[0];

    for(i=0;i<n;i++) {
        suma+=notas[i];

        if(notas[i]>mayor)
            mayor=notas[i];

        if(notas[i]<menor)
            menor=notas[i];

        if(notas[i]>=10.5)
            aprobados++;
        else
            desaprobados++;
    }

    promedio=suma/n;

    cout<<"\n RESULTADOS \n";
    cout<<"Promedio general:\t"<<promedio<<"\n";
    cout<<"Nota mas alta:\t\t"<<mayor<<"\n";
    cout<<"Nota mas baja:\t\t"<<menor<<"\n";
    cout<<"Aprobados:\t\t"<<aprobados<<"\n";
    cout<<"Desaprobados:\t\t"<<desaprobados<<"\n";

    return 0;
}
