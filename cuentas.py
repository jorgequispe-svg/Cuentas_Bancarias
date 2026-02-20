class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    def mostrar_info(self):
        print(f"Titular: {self.titular} | Cuenta: {self.numero_cuenta} | Saldo: Bs{self.saldo}")

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

cuentas = []

def crear_cuenta():
    titular = input("Nombre del titular: ")
    numero = input("Número de cuenta: ")
    saldo = float(input("Saldo inicial: "))
    cuentas.append(CuentaBancaria(titular, numero, saldo))
    print("Cuenta creada.")

def mostrar_cuentas():
    if not cuentas: print("No hay cuentas.")
    else:
        for c in cuentas: c.mostrar_info()

def realizar_deposito():
    num = input("Número de cuenta: ")
    for c in cuentas:
        if c.numero_cuenta == num:
            c.depositar(float(input("Monto a depositar: ")))
            print("Depósito exitoso.")
            return
    print("Cuenta no existe.")

def realizar_retiro():
    num = input("Número de cuenta: ")
    for c in cuentas:
        if c.numero_cuenta == num:
            monto = float(input("Monto a retirar: "))
            if c.retirar(monto): print("Retiro exitoso.")
            else: print("Fondos insuficientes.")
            return
    print("Cuenta no existe.")

while True:
    print("\n===== MENÚ =====\n1. Crear cuenta\n2. Mostrar cuentas\n3. Depositar dinero\n4. Retirar dinero\n5. Salir")
    op = input("Seleccione una opción: ")
    if op == '1': crear_cuenta()
    elif op == '2': mostrar_cuentas()
    elif op == '3': realizar_deposito()
    elif op == '4': realizar_retiro()
    elif op == '5': break
    else: print("Opción no válida.")