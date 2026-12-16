#include <iostream>
using namespace std;

// Muestra el arreglo con formato [a, b, c, ...]
void mostrar(int a[], int n) {
    cout << "[";
    for (int k = 0; k < n; k++) {
        cout << a[k];
        if (k < n - 1) cout << ", ";
    }
    cout << "]";
}

// Muestra los índices: a[0]=64, a[1]=25, ...
void mostrarIndices(int a[], int n) {
    for (int k = 0; k < n; k++) {
        cout << "a[" << k << "]=" << a[k];
        if (k < n - 1) cout << ", ";
    }
    cout << endl;
}

// Intercambia dos valores (por referencia)
void intercambiar(int &x, int &y) {
    int aux = x;
    x = y;
    y = aux;
}

// Busca la posición del menor desde 'inicio', mostrando cada comparación
int posicionMenor(int a[], int n, int inicio) {
    int min = inicio;
    cout << "* min = " << min << " (valor " << a[min] << ")\n";

    for (int j = inicio + 1; j < n; j++) {
        if (a[j] < a[min]) {
            cout << "* j=" << j << ": " << a[j] << " < " << a[min]
                 << " -> min = " << j << endl;
            min = j;
        } else {
            cout << "* j=" << j << ": " << a[j] << " < " << a[min]
                 << "? No" << endl;
        }
    }
    return min;
}

// Ordenación por selección
void ordenacionSeleccion(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        cout << "Pasada " << i + 1 << " (i = " << i << ")\n";

        int min = posicionMenor(a, n, i);

        if (min != i) {
            cout << "* Intercambio a[" << i << "] <-> a[" << min << "] ("
                 << a[i] << " <-> " << a[min] << ")\n";
            intercambiar(a[i], a[min]);
        } else {
            cout << "* min == i, no hay intercambio\n";
        }

        cout << "Resultado: ";
        mostrar(a, n);
        cout << "\n\n";
    }
}

int main() {
    const int N = 5;
    int a[N] = {64, 25, 12, 22, 11};   // datos de la prueba de escritorio

    cout << "Datos de entrada: a = ";
    mostrar(a, N);
    cout << "\nIndices: ";
    mostrarIndices(a, N);
    cout << "\n";

    ordenacionSeleccion(a, N);

    cout << "Arreglo ordenado: ";
    mostrar(a, N);
    cout << endl;

    return 0;
}