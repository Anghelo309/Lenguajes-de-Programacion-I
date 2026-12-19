#include<iostream>
#include<fstream>
#include<string>
#include<iomanip>
#include<limits>
#include<vector>
using namespace std;

struct Registro{
	string nombre, paterno, materno;
	int edad, nota;
};

//lee un numero entero y repite si se ingresa otra cosa
int leerEntero(string mensaje){
	int valor;
	cout<<mensaje;
	while(!(cin>>valor)){
		if(cin.eof())
			exit(0);
		cin.clear();
		cin.ignore(numeric_limits<streamsize>::max(),'\n');
		cout<<"Ingrese un numero valido: ";
	}
	return valor;
}

//lee un texto con espacios
string leerTexto(string mensaje){
	string texto;
	cout<<mensaje;
	getline(cin>>ws, texto); //ws descarta el Enter pendiente
	return texto;
}

//pide los datos de un registro
Registro pedirRegistro(){
	Registro r;
	r.nombre = leerTexto("Nombre: ");
	r.paterno = leerTexto("A.Paterno: ");
	r.materno = leerTexto("A.Materno: ");
	r.edad = leerEntero("Edad: ");
	r.nota = leerEntero("Nota: ");
	return r;
}

//escribe un registro en el archivo
void grabar(ofstream &archivo, Registro r){
	archivo<<r.nombre<<";"<<r.paterno<<";"<<r.materno<<";"<<r.edad<<";"<<r.nota<<endl;
}

//carga todos los registros del archivo
vector<Registro> cargar(){
	vector<Registro> lista;
	ifstream entrada("notas.txt");
	Registro r;
	char sep;
	while(getline(entrada,r.nombre,';') && getline(entrada,r.paterno,';') && getline(entrada,r.materno,';') && entrada>>r.edad>>sep>>r.nota){
		entrada.ignore(numeric_limits<streamsize>::max(),'\n');
		lista.push_back(r);
	}
	return lista;
}

//reescribe el archivo con la lista
bool guardarTodo(vector<Registro> lista){
	ofstream salida("notas.txt");
	if (!salida){
		cout<<"No se puede abrir archivo"<<endl;
		return false;
	}
	for(int i=0;i<lista.size();i++)
		grabar(salida, lista[i]);
	return true;
}

//pide varios registros y los guarda
void guardarRegistros(ofstream &archivo){
	int n = leerEntero("Cuantos registros: ");
	for(int i=1;i<=n;i++){
		cout<<"\nRegistro "<<i<<endl;
		grabar(archivo, pedirRegistro());
	}
}

//crea el archivo desde cero
void escribir(){
	ofstream salida("notas.txt");
	if (!salida){
		cout<<"No se puede crear archivo"<<endl;
		return;
	}
	guardarRegistros(salida);
}

//agrega registros al final
void agregar(){
	ofstream salida("notas.txt",ios::app);
	if (!salida){
		cout<<"No se puede abrir archivo"<<endl;
		return;
	}
	guardarRegistros(salida);
}

//muestra los registros en forma de tabla
void leer(){
	vector<Registro> lista = cargar();
	if (lista.empty()){
		cout<<"No hay registros"<<endl;
		return;
	}
	string separador(65,'-');
	cout<<left<<setw(5)<<"Nro"<<setw(18)<<"Nombre"<<setw(15)<<"A.Paterno"<<setw(15)<<"A.Materno"<<setw(6)<<"Edad"<<setw(6)<<"Nota"<<endl;
	cout<<separador<<endl;
	for(int i=0;i<lista.size();i++){
		Registro r = lista[i];
		cout<<left<<setw(5)<<i+1<<setw(18)<<r.nombre<<setw(15)<<r.paterno<<setw(15)<<r.materno<<setw(6)<<r.edad<<setw(6)<<r.nota<<endl;
	}
	cout<<separador<<endl;
}

//cambia los datos de un registro
void modificar(){
	leer();
	vector<Registro> lista = cargar();
	if (lista.empty())
		return;
	int num = leerEntero("Nro a modificar: ");
	if (num<1 || num>lista.size()){
		cout<<"Ese registro no existe"<<endl;
		return;
	}
	lista[num-1] = pedirRegistro();
	if (guardarTodo(lista))
		cout<<"Registro modificado"<<endl;
}

//elimina un registro
void borrar(){
	leer();
	vector<Registro> lista = cargar();
	if (lista.empty())
		return;
	int num = leerEntero("Nro a borrar: ");
	if (num<1 || num>lista.size()){
		cout<<"Ese registro no existe"<<endl;
		return;
	}
	string resp = leerTexto("Seguro? (s/n): ");
	if (resp!="s" && resp!="S"){
		cout<<"Cancelado"<<endl;
		return;
	}
	lista.erase(lista.begin()+num-1);
	if (guardarTodo(lista))
		cout<<"Registro borrado"<<endl;
}

int main(){
	int opcion;
	do{
		cout<<"\n===== MENU ====="<<endl;
		cout<<"1. Escribir (archivo nuevo)"<<endl;
		cout<<"2. Leer registros"<<endl;
		cout<<"3. Agregar registros"<<endl;
		cout<<"4. Modificar registro"<<endl;
		cout<<"5. Borrar registro"<<endl;
		cout<<"6. Salir"<<endl;
		opcion = leerEntero("Opcion: ");
		switch(opcion){
			case 1:
				escribir();
				break;
			case 2:
				leer();
				break;
			case 3:
				agregar();
				break;
			case 4:
				modificar();
				break;
			case 5:
				borrar();
				break;
			case 6:
				cout<<"Fin del programa"<<endl;
				break;
			default:
				cout<<"Opcion no valida"<<endl;
		}
	}while(opcion!=6);
	return 0;
}