\# Monitor de Integridade de Arquivos em Python (SHA-256)



Projeto prático desenvolvido para o Desafio de Projeto \*\*"Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger"\*\* do bootcamp \*\*Santander - Cibersegurança do Zero a prática\*\* na \[DIO](https://dio.me).



> \*\*Aviso Educacional:\*\* Este repositório tem finalidade estritamente educacional e defensiva (Blue Team), focado em monitoramento de integridade de arquivos (\*FIM — File Integrity Monitoring\*) e medidas de proteção contra ameaças como Ransomware e Keyloggers.



\## Objetivo do Projeto



Em ataques de \*\*Ransomware\*\* ou adulteração não autorizada, arquivos locais são modificados rapidamente. Este projeto implementa um script defensivo em \*\*Python puro\*\* (sem dependências externas) que:



1\. Percorre um diretório alvo (`os.walk`) e lê cada arquivo em \*\*modo binário (`'rb'`)\*\*;

2\. Calcula a assinatura criptográfica \*\*SHA-256\*\* (`hashlib`) de cada arquivo e gera um \*baseline\* em JSON;

3\. Audita posteriormente a mesma pasta, emitindo alertas imediatos caso algum arquivo tenha sido \*\*alterado\*\*, \*\*removido\*\* ou \*\*adicionado\*\*.



\## Estrutura do Repositório





dio-monitor-integridade-python/

|-- README.md

|-- .gitignore

|-- images/

|-- test\_files/

|   |-- doc1.txt

|   \\-- doc2.txt

\\-- scripts/

&#x20;   \\-- verificar\_integridade.py





\## Como Executar



Pré-requisito: \*\*Python 3\*\* instalado (usa apenas bibliotecas nativas: `hashlib`, `json`, `os`, `sys`).





\# 1. Criar o baseline inicial de hashes SHA-256

python scripts/verificar\_integridade.py baseline test\_files



\# 2. Verificar a integridade dos arquivos em relação ao baseline

python scripts/verificar\_integridade.py checar test\_files





\### Exemplo de Saída Observada nos Testes



Alterados: 0 | Removidos: 0 | Novos: 0

\[INTEGRO] Todos os arquivos estao 100% identicos ao baseline!



\# Após simular uma alteração indevida em doc1.txt:

Alterados: 1 | Removidos: 0 | Novos: 0

&#x20; \[ALERTA - ALTERADO] doc1.txt





\## Reflexão sobre Defesa e Proteção contra Malwares



Ao longo das 15 aulas do módulo, ficou claro que entender como ameaças como \*\*Ransomware\*\* e \*\*Keyloggers\*\* atuam é o primeiro passo para estruturar uma \*\*Defesa em Profundidade\*\*:



\- \*\*Antivírus e EDR:\*\* soluções modernas monitoram comportamento anômalo em tempo real (como alterações em massa de arquivos e hooks de teclado), indo além de assinaturas fixas.

\- \*\*Firewall (Entrada e Saída):\*\* restringir tráfego de saída não autorizado ajuda a bloquear exfiltração de dados (como envios suspeitos por portas SMTP).

\- \*\*Sandboxing:\*\* executar arquivos desconhecidos e estudos práticos apenas em Máquinas Virtuais isoladas com \*snapshots\* impede impacto ao ambiente real.

\- \*\*Conscientização do Usuário:\*\* treinar pessoas contra engenharia social, phishing e anexos suspeitos neutraliza o principal vetor de infecção.

\- \*\*Backup Regra 3-2-1:\*\* manter 3 cópias dos dados em 2 mídias diferentes, com pelo menos 1 cópia offline/imutável, garante recuperação sem pagamento de resgate.

\- \*\*Menor Privilégio (PoLP) e MFA:\*\* contas padrão limitam o impacto de scripts maliciosos e a Autenticação Multifator reduz o risco mesmo quando uma senha é comprometida.



\## Tecnologias Utilizadas



\- Python 3 (`hashlib`, `json`, `os`, `sys`)

\- Git e GitHub

