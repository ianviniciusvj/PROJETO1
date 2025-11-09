# 🧮 Trabalho de Programação Distribuída e Paralela — RPC com gRPC (Python)

## **Integrantes do grupo**
- [IAN VINICIUS VIDELA JACÓ, 2213648]  



## **Turma**
TURMA: MULTIVIX VITÓRIA, 2025/2, HORÁRIO: 18H20, QUARTA-FEIRA

---

## **1. Objetivo do Trabalho**
O objetivo deste projeto é implementar um sistema distribuído baseado na arquitetura **Cliente/Servidor**, utilizando o conceito de **Chamada de Procedimento Remoto (RPC)** com a tecnologia **gRPC em Python**.  
O sistema desenvolvido consiste em uma **calculadora distribuída**, capaz de realizar as quatro operações básicas: **soma, subtração, multiplicação e divisão**.

---

## **2. Metodologia de Implementação**
O desenvolvimento foi dividido em três etapas principais:

### **2.1. Definição da Interface (.proto)**
Primeiramente, foi criado um arquivo `.proto` seguindo a sintaxe do **Protocol Buffers (Protobuf)**, especificando as mensagens e os serviços que o sistema utiliza.  
Esse arquivo define as operações remotas disponíveis e os tipos de dados trocados entre o cliente e o servidor.

### **2.2. Geração dos Stubs**
Com o arquivo `.proto` pronto, foram gerados os arquivos de código-fonte automaticamente pelo compilador `grpc_tools.protoc`.  
Esses arquivos (`grpcCalc_pb2.py` e `grpcCalc_pb2_grpc.py`) contêm as definições necessárias para o cliente e o servidor se comunicarem através do protocolo gRPC.

### **2.3. Implementação da Lógica**
- **Servidor:** implementa as funções remotas (soma, subtração, multiplicação e divisão) e aguarda chamadas dos clientes na porta `50051`.  
- **Cliente:** exibe um menu interativo, permitindo ao usuário escolher a operação e informar os operandos.  
  Em seguida, o cliente envia a requisição para o servidor e exibe o resultado retornado.

---

## **3. Testes Realizados**
Foram realizados diversos testes com valores diferentes para cada operação da calculadora.  
O sistema se mostrou estável, retornando os resultados corretos e respondendo rapidamente às solicitações do cliente.  

Testes adicionais incluíram:
- Divisão com valores decimais;  
- Verificação de comportamento em divisões por zero (tratadas adequadamente pelo servidor);  
- Múltiplas requisições consecutivas do mesmo cliente;  
- Execução simultânea de mais de um cliente conectado ao mesmo servidor.

---

## **4. Resultados Obtidos**
O projeto obteve êxito na comunicação remota entre cliente e servidor via gRPC.  
Os resultados mostraram:
- Baixa latência nas respostas;  
- Facilidade de integração entre diferentes sistemas;  
- Código modular e reutilizável;  
- Simplicidade no uso de RPC com Python em comparação a sockets manuais.  

O uso do gRPC e Protobuf mostrou-se eficiente e moderno, sendo ideal para sistemas distribuídos de alto desempenho.

---


## **5. Instruções para Execução**

1. Instalar o Python (versão 3.10 ou superior).  
2. Instalar o gRPC e o Protobuf:  
   
   pip install grpcio grpcio-tools
Gerar os arquivos de suporte (se necessário):

python -m grpc_tools.protoc --proto_path=. --python_out=. --grpc_python_out=. grpcCalc.proto


Iniciar o servidor:

  python server.py

Em outro terminal, executar o cliente:

  python client.py

Escolher a operação desejada e informar os valores conforme o menu interativo.