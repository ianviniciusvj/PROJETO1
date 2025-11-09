# client.py
import grpc
import grpcCalc_pb2
import grpcCalc_pb2_grpc

def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = grpcCalc_pb2_grpc.CalculadoraStub(channel)

    while True:
        print("\n=== Calculadora RPC ===")
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("0 - Sair")
        opcao = input("Escolha a operação: ").strip()

        if opcao == '0':
            print("Encerrando cliente...")
            break

        if opcao not in {'1','2','3','4'}:
            print("Opção inválida.")
            continue

        try:
            x = float(input("Digite o primeiro número: "))
            y = float(input("Digite o segundo número: "))
        except ValueError:
            print("Entrada inválida. Digite números.")
            continue

        req = grpcCalc_pb2.CalcRequest(x=x, y=y)

        try:
            if opcao == '1':
                res = stub.Somar(req)
                print(f"Resultado da soma: {res.resultado}")
            elif opcao == '2':
                res = stub.Subtrair(req)
                print(f"Resultado da subtração: {res.resultado}")
            elif opcao == '3':
                res = stub.Multiplicar(req)
                print(f"Resultado da multiplicação: {res.resultado}")
            elif opcao == '4':
                res = stub.Dividir(req)
                print(f"Resultado da divisão: {res.resultado}")
        except grpc.RpcError as e:
            print("Erro RPC:", e.code(), e.details())

if __name__ == "__main__":
    run()
