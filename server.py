# server.py
from concurrent import futures
import grpc
import grpcCalc_pb2
import grpcCalc_pb2_grpc

class CalculadoraServicer(grpcCalc_pb2_grpc.CalculadoraServicer):
    def Somar(self, request, context):
        return grpcCalc_pb2.CalcResponse(resultado=request.x + request.y)

    def Subtrair(self, request, context):
        return grpcCalc_pb2.CalcResponse(resultado=request.x - request.y)

    def Multiplicar(self, request, context):
        return grpcCalc_pb2.CalcResponse(resultado=request.x * request.y)

    def Dividir(self, request, context):
        if request.y == 0:
            # devolve infinito e sinaliza código OK (pode ser tratado no cliente)
            return grpcCalc_pb2.CalcResponse(resultado=float('inf'))
        return grpcCalc_pb2.CalcResponse(resultado=request.x / request.y)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    grpcCalc_pb2_grpc.add_CalculadoraServicer_to_server(CalculadoraServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Servidor gRPC rodando na porta 50051...")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
