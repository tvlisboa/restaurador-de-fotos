# 🖼️ Restaurador de Fotos Antigas

## 📖 Sobre o Projeto

O **Restaurador de Fotos Antigas** é uma aplicação desktop desenvolvida em Python que permite digitalizar, restaurar e preservar fotografias antigas que estão se deteriorando com o tempo devido à umidade e outros fatores ambientais.

### 🎯 Necessidade do Cliente

O cliente possui fotos antigas de grande valor sentimental que estão se deteriorando progressivamente devido à:
- Umidade
- Exposição ao tempo
- Manchas e desbotamento
- Perda de qualidade e nitidez

A necessidade era criar uma solução simples e eficiente para:
1. **Digitalizar** as fotos físicas em alta qualidade
2. **Restaurar** as imagens através de ajustes de brilho, contraste, nitidez e saturação
3. **Remover** manchas e ruídos causados pela deterioração
4. **Preservar** as memórias através de cópias digitais de alta qualidade
5. **Reimprimir** as fotos restauradas ou criar álbuns digitais

## ✨ Funcionalidades

### 🎨 Ajustes em Tempo Real
- **Brilho**: Clarear ou escurecer fotos
- **Contraste**: Melhorar a definição e separação de tons
- **Nitidez**: Recuperar detalhes desfocados
- **Saturação**: Restaurar cores desbotadas
- **Redução de Ruído**: Remover manchas e imperfeições (5 níveis)

### 👁️ Visualização Lado a Lado
- Compare a foto **original** e a **restaurada** simultaneamente
- Visualização em tempo real ao ajustar os controles
- Interface intuitiva e responsiva

### 💾 Opções de Salvamento Flexíveis
- **Múltiplos formatos**: JPEG (alta qualidade 95%), PNG (sem perda), TIFF (profissional)
- **Tamanhos personalizáveis**:
  - Tamanho Original
  - 1920x1080 (Full HD) - ideal para TVs e monitores
  - 1280x720 (HD)
  - 800x600 (Web)
- **Escolha do diretório**: Salve onde preferir
- **Informações detalhadas**: Veja o tamanho de cada arquivo gerado

### 🎯 Recursos Extras
- **Duplo clique** em qualquer slider para resetá-lo
- **Botão de reset geral** para voltar todos ajustes ao padrão
- Informações da foto: dimensões e tamanho do arquivo
- Interface profissional e fácil de usar

## 🖥️ Tecnologias Utilizadas

- **Python 3.x**
- **Tkinter**: Interface gráfica
- **Pillow (PIL)**: Processamento e manipulação de imagens
- **ImageEnhance**: Ajustes de brilho, contraste, saturação e nitidez
- **ImageFilter**: Filtros de suavização e remoção de ruído

---

## 🚀 Instalação e Execução

### Pré-requisitos

- Python 3.7 ou superior instalado
- pip (gerenciador de pacotes do Python)

### Passo 1: Clone o Repositório

```bash
git clone https://github.com/seu-usuario/restaurador-fotos-antigas.git
cd restaurador-fotos-antigas
```

### Passo 2: Instale as Dependências

```bash
pip install pillow
```

> **Nota**: O Tkinter geralmente já vem instalado com o Python. Caso não tenha:
> - **Windows/Mac**: Já incluído
> - **Linux (Ubuntu/Debian)**: `sudo apt-get install python3-tk`
> - **Linux (Fedora)**: `sudo dnf install python3-tkinter`

### Passo 3: Execute a Aplicação

```bash
python restaurador.py
```

### 📦 Instalação Alternativa com Ambiente Virtual (Recomendado)

```bash
# Crie um ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instale as dependências
pip install pillow

# Execute a aplicação
python restaurador.py
```

---

## 📝 Como Usar

1. **Abra a aplicação** executando `python restaurador.py`
2. **Clique em "📁 Selecionar Foto"** e escolha uma imagem
3. **Ajuste os controles** à esquerda:
   - Mova os sliders para ver mudanças em tempo real
   - Duplo clique em um slider para resetá-lo
4. **Compare** as fotos lado a lado (Original vs Restaurada)
5. **Configure o salvamento**:
   - Escolha os formatos desejados (JPEG, PNG, TIFF)
   - Selecione o tamanho de saída
   - Defina o diretório de salvamento (clique no ícone 📂)
6. **Clique em "💾 Salvar Foto Restaurada"**

### 💡 Dicas de Uso

- **Fotos escuras**: Aumente o Brilho
- **Fotos sem contraste**: Aumente o Contraste
- **Cores desbotadas**: Aumente a Saturação
- **Fotos desfocadas**: Aumente a Nitidez (cuidado para não exagerar)
- **Manchas e ruído**: Use a Redução de Ruído (comece com nível 2-3)
- **Duplo clique** é seu amigo para experimentar rapidamente!

---

## 📸 Screenshots

> **Nota**: Adicione aqui capturas de tela da aplicação em uso

---

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

---

## 👨‍💻 Autor

Desenvolvido para preservação de memórias e restauração de fotos antigas.

---

## 🆘 Suporte

Se encontrar algum problema ou tiver dúvidas:
1. Verifique se todas as dependências estão instaladas
2. Certifique-se de estar usando Python 3.7+
3. Abra uma issue no GitHub com detalhes do erro

---

**⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!**
