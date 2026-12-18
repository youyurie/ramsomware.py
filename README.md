# ramsomware.py
> It is a simple ramsonware that works in a controlled environment.

# Ransomware Simples em Python (Lab)

> **Nota:** Projeto desenvolvido para fins exclusivamente educacionais em ambiente controlado.

## O que é e para que serve
Um **ransomware** é um tipo de malware que criptografa arquivos de um sistema para impedir o acesso a eles, geralmente exigindo um resgate pela chave de descriptografia.

Neste laboratório, o objetivo é **entender na prática como funciona o processo de criptografia e descriptografia de arquivos** de forma segura e controlada.

## Escopo e Limitações
- **Linguagem:** Python
- **Diretório alvo:** funciona **apenas** dentro da pasta `test_files` (garantindo que nenhum arquivo do sistema seja afetado durante os testes).

## Defesas e Cuidados

### Como se proteger de Ransomware
- **Backups regulares e isolados:** manter cópias de segurança offline ou imutáveis (regra 3-2-1), pois backups conectados na mesma rede também podem ser criptografados.
- **Princípio do menor privilégio:** restringir permissões de usuários e serviços para limitar o alcance caso um processo malicioso seja executado.
- **Atualizações em dia:** aplicar patches de segurança no sistema operacional e em aplicações para fechar vulnerabilidades exploráveis.
- **EDR / Antivírus:** usar soluções que detectam comportamento anômalo, como leitura e renomeação/criptografia em massa de arquivos.
- **Conscientização:** evitar abrir anexos suspeitos, links de phishing ou executar binários de origem desconhecida.

### Cuidados no Laboratório
- Executar os testes sempre em **máquina virtual isolada** e nunca em ambiente de produção.
- Manter a trava de escopo no código (ex.: atuar apenas em `test_files`) para evitar perda acidental de arquivos pessoais.
