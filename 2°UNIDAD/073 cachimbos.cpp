#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int N = 7;
string dias[N] = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};

void mostrar(string titulo, int a[]){
	cout << titulo;
	for(int i = 0; i < N; i++){
		cout << a[i] << " ";
	}
	cout << endl;
}

void copiar(int origen[], int destino[]){
	for(int i = 0; i < N; i++){
		destino[i] = origen[i];
	}
}

// Seleccion: mayor a menor
void seleccion(int a[], int &comp, int &interc){
	comp = 0;
	interc = 0;
	for(int i = 0; i < N - 1; i++){
		int pos = i;
		for(int j = i + 1; j < N; j++){
			comp++;
			if(a[j] > a[pos]){
				pos = j;
			}
		}
		if(pos != i){
			int aux = a[i];
			a[i] = a[pos];
			a[pos] = aux;
			interc++;
		}
	}
}

// Insercion: mayor a menor (desplazamientos = movimientos)
void insercion(int a[], int &comp, int &mov){
	comp = 0;
	mov = 0;
	for(int i = 1; i < N; i++){
		int clave = a[i];
		int j = i - 1;
		while(j >= 0){
			comp++;
			if(a[j] < clave){
				a[j + 1] = a[j];
				mov++;
				j--;
			}
			else{
				break;
			}
		}
		a[j + 1] = clave;
	}
}

// Busqueda secuencial del gasto maximo en la lista original
int buscarMayor(int a[], int &comp){
	comp = 0;
	int maximo = a[0];
	int pos = 0;
	for(int i = 1; i < N; i++){
		comp++;
		if(a[i] > maximo){
			maximo = a[i];
			pos = i;
		}
	}
	return pos;
}

void probar(string nombre, int base[]){
	int a[N], b[N];
	int cs, is, ci, mi;
	copiar(base, a);
	copiar(base, b);
	seleccion(a, cs, is);
	insercion(b, ci, mi);
	cout << "\n--- " << nombre << " ---" << endl;
	mostrar("Entrada:    ", base);
	mostrar("Seleccion:  ", a);
	cout << "  Comparaciones: " << cs << " | Intercambios: " << is << endl;
	mostrar("Insercion:  ", b);
	cout << "  Comparaciones: " << ci << " | Desplazamientos: " << mi << endl;
}

int main(){
	int gastos[N] = {12, 5, 20, 8, 15, 3, 10};
	int orden[N];

	// 1. Ordenar con seleccion
	copiar(gastos, orden);
	int compS, intS;
	seleccion(orden, compS, intS);
	cout << "=== 1. ORDENAMIENTO POR SELECCION (mayor a menor) ===" << endl;
	mostrar("Original: ", gastos);
	mostrar("Ordenado: ", orden);

	// 2. Total, promedio, dias sobre el promedio
	int total = 0;
	for(int i = 0; i < N; i++){
		total += gastos[i];
	}
	double promedio = (double)total / N;
	int sobre = 0;
	for(int i = 0; i < N; i++){
		if(gastos[i] > promedio){
			sobre++;
		}
	}
	cout << "\n=== 2. ESTADISTICAS ===" << endl;
	cout << "Total: S/ " << total << endl;
	cout << fixed << setprecision(2);
	cout << "Promedio: S/ " << promedio << endl;
	cout << "Dias por encima del promedio: " << sobre << endl;

	// 3. Busqueda secuencial
	int compB;
	int pos = buscarMayor(gastos, compB);
	cout << "\n=== 3. BUSQUEDA SECUENCIAL ===" << endl;
	cout << "Gasto mas alto: S/ " << gastos[pos] << " el dia " << dias[pos] << " (" << compB << " comparaciones)" << endl;

	// 4. Seleccion vs insercion
	int b[N], compI, movI;
	copiar(gastos, b);
	insercion(b, compI, movI);
	cout << "\n=== 4. SELECCION vs INSERCION (lista original) ===" << endl;
	cout << "Seleccion -> Comparaciones: " << compS << " | Intercambios: " << intS << endl;
	cout << "Insercion -> Comparaciones: " << compI << " | Desplazamientos: " << movI << endl;

	// 5. Escenarios extra
	int yaOrdenado[N] = {20, 15, 12, 10, 8, 5, 3};
	int invertido[N] = {3, 5, 8, 10, 12, 15, 20};
	cout << "\n=== 5. ESCENARIOS EXTRA ===";
	probar("Ya ordenado (mayor a menor)", yaOrdenado);
	probar("Invertido (menor a mayor)", invertido);

	return 0;
}