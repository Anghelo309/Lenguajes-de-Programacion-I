#include<iostream>
using namespace std;
void imprimirNumeros(int inicio, int fin);//modular
//modular modular
int main(){
	imprimirNumeros(1, 10);// Imprimir nnmerode 1 al 10	
}
// ImprimirNumeros (int inicio, int fin)
void imprimirNumeros(int inicio, int fin) {
	for(int i=inicio; i<=fin; ++i) {
		std::cout << i << " ";
	}
	std::cout << std::endl;
}