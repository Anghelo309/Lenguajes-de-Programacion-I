/*
La empresa "Distribuidora Altiplano" desea ordenar de menor a mayor los sueldos
de sus empleados para generar su reporte de planilla. El programa permite
registrar los sueldos, elegir el metodo de ordenamiento y mostrar su
procedimiento paso a paso (prueba de escritorio).

Entradas:
    - Opcion del menu de entrada
    - Cantidad de empleados
    - Sueldo de cada empleado
    - Opcion del menu de ordenamiento

Salidas:
    - Sueldos originales
    - Prueba de escritorio del metodo elegido
    - Sueldos ordenados de menor a mayor
*/

#include <iostream>
using namespace std;

int llamada=0;

void mostrar(int a[], int n) {
    for(int i=0; i<n; i++)
        cout<<a[i]<<"\t";
    cout<<endl;
}

void mostrarArreglo(int a[], int n) {
    cout<<"[";

    for(int i=0; i<n; i++) {
        cout<<a[i];

        if(i<n-1)
            cout<<", ";
    }

    cout<<"]";
}

void mostrarRango(int a[], int inicio, int fin) {
    cout<<"[";

    for(int i=inicio; i<=fin; i++) {
        cout<<a[i];

        if(i<fin)
            cout<<", ";
    }

    cout<<"]";
}

void copiar(int origen[], int destino[], int n) {
    for(int i=0; i<n; i++)
        destino[i]=origen[i];
}

void intercambiar(int &x, int &y) {
    int aux=x;
    x=y;
    y=aux;
}

void seleccion(int a[], int n) {
    for(int i=0; i<n-1; i++) {
        int menor=i;

        cout<<"\nPasada "<<i+1<<": i="<<i<<", se busca el menor desde la posicion "<<i<<"\n";
        cout<<"j\ta[j]\tmenor\ta[j]<menor?\n";

        for(int j=i+1; j<n; j++) {
            cout<<j<<"\t"<<a[j]<<"\t"<<a[menor]<<"\t";

            if(a[j]<a[menor]) {
                menor=j;
                cout<<"Si, nuevo menor="<<a[menor]<<"\n";
            }
            else
                cout<<"No\n";
        }

        cout<<"Menor encontrado: "<<a[menor]<<" (posicion "<<menor<<")";

        if(menor!=i)
            cout<<" -> intercambio a["<<i<<"] con a["<<menor<<"]\n";
        else
            cout<<" -> ya esta en su lugar, no hay intercambio\n";

        intercambiar(a[i], a[menor]);

        cout<<"Arreglo: ";
        mostrarArreglo(a, n);
        cout<<endl;
    }
}

void burbuja(int a[], int n) {
    for(int i=0; i<n-1; i++) {
        cout<<"\nPasada "<<i+1<<":\n";
        cout<<"j\ta[j]\ta[j+1]\ta[j]>a[j+1]?\tArreglo\n";

        for(int j=0; j<n-1-i; j++) {
            cout<<j<<"\t"<<a[j]<<"\t"<<a[j+1]<<"\t";

            if(a[j]>a[j+1]) {
                intercambiar(a[j], a[j+1]);
                cout<<"Si, intercambia\t";
            }
            else
                cout<<"No\t\t";

            mostrarArreglo(a, n);
            cout<<endl;
        }

        cout<<"Fin de pasada: "<<a[n-1-i]<<" queda en la posicion "<<n-1-i<<"\n";
    }
}

void insercion(int a[], int n) {
    for(int i=1; i<n; i++) {
        int clave=a[i];
        int j=i-1;

        cout<<"\nPasada "<<i<<": clave="<<clave<<" (posicion "<<i<<")\n";
        cout<<"j\ta[j]\ta[j]>clave?\tAccion\n";

        while(j>=0 && a[j]>clave) {
            cout<<j<<"\t"<<a[j]<<"\tSi\t\tdesplaza a["<<j<<"] a la posicion "<<j+1<<"\n";
            a[j+1]=a[j];
            j--;
        }

        if(j>=0)
            cout<<j<<"\t"<<a[j]<<"\tNo\t\tse detiene\n";
        else
            cout<<"-\t-\t-\t\tse llego al inicio\n";

        a[j+1]=clave;

        cout<<"Se inserta "<<clave<<" en la posicion "<<j+1<<"\n";
        cout<<"Arreglo: ";
        mostrarArreglo(a, n);
        cout<<endl;
    }
}

void insercionIncremento(int a[], int n) {
    int paso=1;

    for(int salto=n/2; salto>0; salto/=2) {
        cout<<"\n===== Incremento = "<<salto<<" =====\n";

        for(int i=salto; i<n; i++) {
            int clave=a[i];
            int j=i;

            cout<<"\nPasada "<<paso<<": clave="<<clave<<" (posicion "<<i<<")\n";
            paso++;
            cout<<"j\ta[j-inc]\ta[j-inc]>clave?\tAccion\n";

            while(j>=salto && a[j-salto]>clave) {
                cout<<j<<"\t"<<a[j-salto]<<"\tSi\t\tdesplaza a["<<j-salto<<"] a la posicion "<<j<<"\n";
                a[j]=a[j-salto];
                j-=salto;
            }

            if(j>=salto)
                cout<<j<<"\t"<<a[j-salto]<<"\tNo\t\tse detiene\n";
            else
                cout<<j<<"\t-\t-\t\tno hay mas elementos a comparar\n";

            a[j]=clave;

            cout<<"Se inserta "<<clave<<" en la posicion "<<j<<"\n";
            cout<<"Arreglo: ";
            mostrarArreglo(a, n);
            cout<<endl;
        }
    }
}

int particion(int a[], int n, int inicio, int fin) {
    int pivote=a[fin];
    int i=inicio-1;

    cout<<"\nLlamada "<<llamada<<": rango ("<<inicio<<","<<fin<<"), pivote="<<pivote<<"\n";
    cout<<"Subarreglo: ";
    mostrarRango(a, inicio, fin);
    cout<<endl;
    cout<<"j\ta[j]\ta[j]<=pivote?\ti\tAccion\t\tArreglo\n";

    for(int j=inicio; j<fin; j++) {
        cout<<j<<"\t"<<a[j]<<"\t";

        if(a[j]<=pivote) {
            i++;
            intercambiar(a[i], a[j]);
            cout<<"Si\t\t"<<i<<"\tswap("<<i<<","<<j<<")\t";
        }
        else
            cout<<"No\t\t"<<i<<"\tnada\t\t";

        mostrarArreglo(a, n);
        cout<<endl;
    }

    intercambiar(a[i+1], a[fin]);

    cout<<"Pivote "<<pivote<<" a la posicion "<<i+1<<" (intercambio a["<<i+1<<"] con a["<<fin<<"])\n";
    cout<<"Arreglo: ";
    mostrarArreglo(a, n);
    cout<<endl;

    return i+1;
}

void rapido(int a[], int n, int inicio, int fin) {
    if(inicio<fin) {
        llamada++;
        int p=particion(a, n, inicio, fin);

        rapido(a, n, inicio, p-1);
        rapido(a, n, p+1, fin);
    }
    else if(inicio==fin)
        cout<<"\nRango ("<<inicio<<","<<fin<<"): un solo elemento, ya esta ordenado\n";
}

void menuOrdenar(int original[], int n) {
    int trabajo[100];
    int opcion;

    do {
        cout<<"\n===== METODOS DE ORDENAMIENTO =====\n";
        cout<<"1. Por seleccion\n";
        cout<<"2. Burbuja\n";
        cout<<"3. Por insercion\n";
        cout<<"4. Por insercion con incremento\n";
        cout<<"5. Ordenamiento rapido\n";
        cout<<"0. Volver al menu de entrada\n";
        cout<<"Opcion: ";
        cin>>opcion;

        if(opcion>=1 && opcion<=5) {
            copiar(original, trabajo, n);

            cout<<"\nSueldos originales:\n";
            mostrar(original, n);

            switch(opcion) {
                case 1:
                    cout<<"\n===== PRUEBA DE ESCRITORIO: POR SELECCION =====\n";
                    seleccion(trabajo, n);
                    break;

                case 2:
                    cout<<"\n===== PRUEBA DE ESCRITORIO: BURBUJA =====\n";
                    burbuja(trabajo, n);
                    break;

                case 3:
                    cout<<"\n===== PRUEBA DE ESCRITORIO: POR INSERCION =====\n";
                    insercion(trabajo, n);
                    break;

                case 4:
                    cout<<"\n===== PRUEBA DE ESCRITORIO: POR INSERCION CON INCREMENTO =====\n";
                    insercionIncremento(trabajo, n);
                    break;

                case 5:
                    cout<<"\n===== PRUEBA DE ESCRITORIO: ORDENAMIENTO RAPIDO =====\n";
                    llamada=0;
                    rapido(trabajo, n, 0, n-1);
                    break;
            }

            cout<<"\nResultado final:\n";
            mostrar(trabajo, n);
        }
        else if(opcion!=0)
            cout<<"\nOpcion invalida\n";

    } while(opcion!=0);
}

int main() {
    int original[100];
    int n=0, opcion;

    do {
        cout<<"\n===== DISTRIBUIDORA ALTIPLANO =====\n";
        cout<<"1. Ingresar sueldos de empleados\n";
        cout<<"2. Mostrar sueldos ingresados\n";
        cout<<"3. Ordenar sueldos\n";
        cout<<"0. Salir\n";
        cout<<"Opcion: ";
        cin>>opcion;

        switch(opcion) {
            case 1:
                cout<<"\nCantidad de empleados (max 100): ";
                cin>>n;

                if(n<1 || n>100) {
                    cout<<"Cantidad invalida\n";
                    n=0;
                    break;
                }

                for(int i=0; i<n; i++) {
                    cout<<"Sueldo del empleado "<<i+1<<": ";
                    cin>>original[i];
                }
                break;

            case 2:
                if(n==0)
                    cout<<"\nPrimero debe ingresar los sueldos\n";
                else {
                    cout<<"\nSueldos ingresados:\n";
                    mostrar(original, n);
                }
                break;

            case 3:
                if(n==0)
                    cout<<"\nPrimero debe ingresar los sueldos\n";
                else
                    menuOrdenar(original, n);
                break;

            case 0:
                cout<<"\nFin del programa\n";
                break;

            default:
                cout<<"\nOpcion invalida\n";
        }

    } while(opcion!=0);

    return 0;
}