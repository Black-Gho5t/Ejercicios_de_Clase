use rand::Rng;
use std::io;

fn swap_m(po1: usize, po2: usize, lista: &mut Vec<i32>) {
    let temp = lista[po1];
    lista[po1] = lista[po2];
    lista[po2] = temp;
}

fn main() {
    let mut random = rand::thread_rng();
    let mut numero: usize = 0;

    // let mut lista = vec![];
    while numero < 4 {
        let mut index = String::new();
        println!("De cuantos caracteres sera la lista? No menor a 4 caracteres.");
        io::stdin()
            .read_line(&mut index)
            .expect("error al obtener numero");
        numero = match index.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Numero no valido.");
                return;
            }
        };
        if numero >= 4 {
            break;
        }
    }

    let mut lista: Vec<i32> = vec![];
    for _i in 0..numero {
        lista.push(random.gen_range(1..99));
    }

    let mut ordenada = lista.clone();
    ordenada.sort();
    // println!("{:?}",ordenada);
    println!("");

    let mut indices: Vec<usize> = vec![];
    for k in 0..numero {
        indices.push(k);
    }

    // ================= lista de indices ===================
    let mut indexs: Vec<usize> = vec![];
    for j in 0..numero {
        indexs.push(j + 1);
    }

    while lista != ordenada {
        println!("======================= LISTA A ORDENAR ======================");
        println!("                    {:?}", lista);
        println!("                       {:?}", indexs);
        println!("===============================================================");
        println!("Lista desordenada. ingrese un numero de entre los indices debajo de la lista.");
        println!("El primer numero sera intercambiado por el segundo");
        let mut posicion: String = String::new();
        let mut cambio: String = String::new();
        io::stdin()
            .read_line(&mut posicion)
            .expect("error al obtener numero");
        let position: usize = match posicion.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Numero no valido.");
                return;
            }
        };

        println!("Ingrese el segundo numero.");
        io::stdin()
            .read_line(&mut cambio)
            .expect("error al obtener numero");
        let intercambio: usize = match cambio.trim().parse() {
            Ok(num) => num,
            Err(_) => {
                println!("Numero no valido.");
                return;
            }
        };
        if (position < 0 || position > numero)
            || (intercambio < 0 || intercambio > numero)
            || (position == intercambio)
        {
            println!("Ha ingresado una convinacion de indices invalida.");
            println!("Intente de nuevo.");
        } else if position > intercambio {
            println!("*****Los intercambios se hacen hacia la derecha por lo que el primer");
            println!("*****numero no debe ser mayor al segundo numero. Intente de nuevo.");
        }else{
            swap_m(position - 1, intercambio - 1, &mut lista);
        }
    }

    if lista == ordenada{
        println!("Has logrado ordenar la lista!!");
        println!("======================= LISTA A ORDENAR ======================");
        println!("                    {:?}", lista);
        println!("===============================================================");
    }
}
