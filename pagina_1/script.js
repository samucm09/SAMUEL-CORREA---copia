alert("¡Bienvenido a mi pagina web!")
/*es una funcion que muestra una ventana emergente con mensaje
se ejecuta inmediatamente cuando la pagina carga*/
console.log("La pagina cargo correctamente")
/*La consola es una herramienta para programadores(F12 PARA ABRIRLA),
los usuarios normales no lo ven*/
function saludar(){
    alert("Gracias por visitar mi pagina")
}
function Preguntarnombre(){
    let nombre= prompt("¿Como te llamas?")
    /*para que el usuario escriba su nombre*/
    if (nombre !== null && nombre !== ""){
        alert("Mucho gusto "+nombre+ " espero que te guste mi pagina")
    }else {
        alert("Igual eres bienvenido")
    }
} 