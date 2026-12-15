RentSmart — Sistema de Orçamento de Locação

Projeto desenvolvido em Python com Programação Orientada a Objetos para automatizar os orçamentos de locação da R.M Imóveis, substituindo o cálculo manual e gerando a projeção financeira dos primeiros 12 meses de contrato.

Regras de Negócio Implementadas

Valores base mensais:

Apartamento (1 quarto): R$ 700,00

Casa (1 quarto): R$ 900,00

Estúdio: R$ 1.200,00

Adicional de 2 quartos:

Apartamento: + R$ 200,00

Casa: + R$ 250,00

Garagem e estacionamento:

Apartamento ou Casa: + R$ 300,00 por vaga de garagem (0 ou 1)

Estúdio: R$ 250,00 para até 2 vagas de estacionamento + R$ 60,00 por cada vaga adicional acima de 2

Desconto sem crianças:

5% de desconto sobre o valor do aluguel mensal (após somar os adicionais), aplicado exclusivamente para Apartamento quando o cliente não possui crianças.

Taxa contratual:

Valor fixo de R$ 2.000,00, apresentado separadamente do aluguel mensal e parcelável de 1 a 5 vezes.

Projeção anual (CSV):

Geração automática do arquivo projecao_12_meses.csv com os valores detalhados de cada mês do primeiro ano.

Estrutura do Projeto

trabalho.py: Código-fonte principal com toda a lógica de validação, cálculo e geração do CSV.

projecao_12_meses.csv: Arquivo CSV gerado pelo sistema contendo as colunas mes, aluguel_mensal, parcela_taxa_contratual e desembolso_total_mes.

README.md: Documentação de apresentação e execução do projeto.

Organização em Classes (POO)

Imovel: Classe base com os atributos quartos e vagas e os métodos nome_categoria(), calcular_valor_base(), calcular_adicionais() e calcular_aluguel_mensal(possui_criancas).

Apartamento(Imovel): Implementa o valor base de R$ 700,00, adicionais de quarto/vaga e o desconto de 5% quando não há crianças.

Casa(Imovel): Implementa o valor base de R$ 900,00 e os adicionais de 2 quartos e garagem.

Estudio(Imovel): Implementa o valor base de R$ 1.200,00 e a regra de pacote de vagas mais vagas extras.

ContratoLocacao: Gerencia os dados do cliente, o imóvel escolhido, o parcelamento da taxa contratual de R$ 2.000,00, a exibição do resumo (gerar_resumo()) e a exportação da planilha (exportar_projecao_12_meses()).

Como Executar

Certifique-se de ter o Python 3 instalado na máquina.

Abra o terminal na pasta onde está o arquivo trabalho.py.

Execute o comando:

python trabalho.py

Informe o nome do cliente, o tipo de imóvel, a quantidade de quartos/vagas, se possui crianças (s ou n) e o número de parcelas da taxa contratual (1 a 5).

Ao final, o resumo aparecerá no terminal e o arquivo projecao_12_meses.csv será salvo na mesma pasta.