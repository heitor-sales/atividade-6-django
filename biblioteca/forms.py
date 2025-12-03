from django import forms
from .models import Autor, Editora, Livro, Publica

# 1. Formulário para Autor
class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome'] # O 'id' é automático, só precisamos do campo 'nome'
        labels = {
            'nome': 'Nome do Autor',
        }
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'})
        }

# 2. Formulário para Editora
class EditoraForm(forms.ModelForm):
    class Meta:
        model = Editora
        fields = ['nome']
        labels = {
            'nome': 'Nome da Editora',
        }
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'})
        }

# 3. Formulário para Livro
class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        # Incluímos todos os campos, exceto o 'id'
        fields = ['isbn', 'titulo', 'publicacao', 'preco', 'estoque', 'editora']
        
        labels = {
            'isbn': 'ISBN',
            'titulo': 'Título do Livro',
            'publicacao': 'Data de Publicação',
            'preco': 'Preço (R$)',
            'estoque': 'Estoque Inicial',
            'editora': 'Editora',
        }
        
        widgets = {
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            # Usando DateInput para um melhor controle de data no HTML
            'publicacao': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}), 
            'preco': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'estoque': forms.NumberInput(attrs={'class': 'form-control'}),
            # Select padrão para a ForeignKey 'editora'
            'editora': forms.Select(attrs={'class': 'form-control'}),
        }


# 4. Formulário para a Tabela de Ligação (Publica)
# O foco principal é a ligação N:N, aqui garantimos a seleção de Autor e Livro.
class PublicaForm(forms.ModelForm):
    class Meta:
        model = Publica
        fields = ['autor', 'livro']
        
        labels = {
            'autor': 'Selecione o Autor',
            'livro': 'Selecione o Livro',
        }

        widgets = {
            'autor': forms.Select(attrs={'class': 'form-control'}),
            'livro': forms.Select(attrs={'class': 'form-control'}),
        }