#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int N = 8;

struct Plato{
	string nombre;
	double precio;
	int unidades;
	double ingreso;
};

// Datos del enunciado (en el orden de la pizarra)
Plato datos[N] = {
	{"Aji de gallina", 8, 45, 0},
	{"Chairo", 5, 60, 0},
	{"Trucha frita", 12, 25, 0},
	{"Lomo saltado", 10, 50, 0},
	{"Sopa de quinua", 4, 70, 0},
	{"Pollo broaster", 9, 40, 0},
	{"Cuy chactado", 25, 8, 0},
	{"Tallarin saltado", 7, 30, 0}
};

const double LIMITE = 250;

void copiar(Plato origen[], Plato destino[]){
	for(int i = 0; i < N; i++){
		destino[i] = origen[i];
	}
}

void mostrar(string titulo, Plato a[]){
	cout << titulo << endl;
	for(int i = 0; i < N; i++){
		cout << "  " << (i + 1) << ". " << left << setw(18) << a[i].nombre << right
			<< "S/ " << setw(6) << a[i].ingreso << "  (" << a[i].unidades << " und)" << endl;
	}
}

// Criterios: 1) mayor ingreso, 2) si empatan, mayor cantidad de unidades
bool debeIntercambiar(Plato x, Plato y){
	if(x.ingreso < y.ingreso){
		return true;
	}
	if(x.ingreso == y.ingreso && x.unidades < y.unidades){
		return true;
	}
	return false;
}

// Burbuja con bandera
void burbuja(Plato a[], int &comp, int &interc, int &pasadas){
	comp = 0;
	interc = 0;
	pasadas = 0;
	bool huboCambio = true;
	for(int i = 0; i < N - 1 && huboCambio; i++){
		huboCambio = false;
		pasadas++;
		for(int j = 0; j < N - 1 - i; j++){
			comp++;
			if(debeIntercambiar(a[j], a[j + 1])){
				Plato aux = a[j];
				a[j] = a[j + 1];
				a[j + 1] = aux;
				interc++;
				huboCambio = true;
			}
		}
	}
}

// Busqueda secuencial por nombre: devuelve puesto (1..N) o -1
int buscarPorNombre(Plato a[], string nombre, int &comp){
	comp = 0;
	for(int i = 0; i < N; i++){
		comp++;
		if(a[i].nombre == nombre){
			return i + 1;
		}
	}
	return -1;
}

// Primer plato del ranking con ingreso menor al limite
int buscarMenorLimite(Plato a[], int &comp){
	comp = 0;
	for(int i = 0; i < N; i++){
		comp++;
		if(a[i].ingreso < LIMITE){
			return i + 1;
		}
	}
	return -1;
}

void probar(string nombre, Plato base[]){
	Plato a[N];
	int c, s, p;
	copiar(base, a);
	burbuja(a, c, s, p);
	cout << "\n--- " << nombre << " ---" << endl;
	cout << "Comparaciones: " << c << " | Intercambios: " << s << " | Pasadas: " << p << endl;
}

int main(){
	// 1. Ingreso de cada plato
	for(int i = 0; i < N; i++){
		datos[i].ingreso = datos[i].precio * datos[i].unidades;
	}
	cout << fixed << setprecision(2);
	cout << "=== 1. INGRESO DE CADA PLATO ===" << endl;
	for(int i = 0; i < N; i++){
		cout << left << setw(18) << datos[i].nombre << right << "S/ " << datos[i].precio
			<< " x " << datos[i].unidades << " = S/ " << datos[i].ingreso << endl;
	}

	// 2. Ranking con burbuja con bandera
	Plato ranking[N];
	int comp, interc, pasadas;
	copiar(datos, ranking);
	burbuja(ranking, comp, interc, pasadas);
	cout << "\n=== 2. RANKING (burbuja con bandera) ===" << endl;
	mostrar("Ranking:", ranking);

	// 3. Totales, promedio, platos sobre el promedio, plato mas vendido
	double total = 0;
	int unidadesTotales = 0;
	for(int i = 0; i < N; i++){
		total += datos[i].ingreso;
		unidadesTotales += datos[i].unidades;
	}
	double promedio = total / N;
	int sobre = 0;
	int masVendido = 0;
	for(int i = 0; i < N; i++){
		if(datos[i].ingreso > promedio){
			sobre++;
		}
		if(datos[i].unidades > datos[masVendido].unidades){
			masVendido = i;
		}
	}
	cout << "\n=== 3. ESTADISTICAS ===" << endl;
	cout << "Ingreso total: S/ " << total << endl;
	cout << "Ingreso promedio: S/ " << promedio << endl;
	cout << "Platos que superan el promedio: " << sobre << endl;
	cout << "Unidades totales: " << unidadesTotales << endl;
	cout << "Plato mas vendido: " << datos[masVendido].nombre << " (" << datos[masVendido].unidades << " und)" << endl;

	// 4. Busquedas secuenciales sobre el ranking
	int cb;
	cout << "\n=== 4. BUSQUEDA SECUENCIAL ===" << endl;
	string buscado1 = "Lomo saltado";
	string buscado2 = "Pizza";
	int pos = buscarPorNombre(ranking, buscado1, cb);
	cout << "(a) '" << buscado1 << "': ";
	if(pos != -1){
		cout << "puesto " << pos << " (" << cb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << cb << " comparaciones)" << endl;
	}
	pos = buscarPorNombre(ranking, buscado2, cb);
	cout << "(a) '" << buscado2 << "': ";
	if(pos != -1){
		cout << "puesto " << pos << " (" << cb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << cb << " comparaciones)" << endl;
	}
	pos = buscarMenorLimite(ranking, cb);
	cout << "(b) Primer plato con ingreso < S/ " << LIMITE << ": ";
	if(pos != -1){
		cout << ranking[pos - 1].nombre << " en el puesto " << pos << " (" << cb << " comparaciones)" << endl;
	}
	else{
		cout << "ninguno (" << cb << " comparaciones)" << endl;
	}

	// 5. Conteos y escenarios extra
	cout << "\n=== 5. COMPARACIONES, INTERCAMBIOS Y PASADAS ===" << endl;
	cout << "Lista original -> Comparaciones: " << comp << " | Intercambios: " << interc << " | Pasadas: " << pasadas << endl;

	Plato yaOrdenado[N];
	Plato invertido[N];
	copiar(ranking, yaOrdenado);
	for(int i = 0; i < N; i++){
		invertido[i] = ranking[N - 1 - i];
	}
	probar("Escenario: ya ordenado", yaOrdenado);
	probar("Escenario: invertido", invertido);

	return 0;
}