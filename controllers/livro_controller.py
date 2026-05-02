from flask import Blueprint, render_template, request, redirect, url_for
from models.livro_model import buscar_livros, adicionar_item_carrinho, obter_carrinho

livro_bp = Blueprint('livro_bp', __name__, template_folder='../views')

@livro_bp.route('/', methods=['GET', 'POST'])
def index():
    termo = ""
    if request.method == 'POST':
        termo = request.form.get('termo_busca', '')

    livros_filtrados = buscar_livros(termo)
    itens_carrinho = obter_carrinho()

    return render_template('index.html', livros=livros_filtrados, termo_pesquisado=termo, total_carrinho=len(itens_carrinho))

@livro_bp.route('/adicionar/<titulo>', methods=['POST'])
def adicionar(titulo):

    adicionar_item_carrinho(titulo)
    return redirect(url_for('livro_bp.index'))

@livro_bp.route('/carrinho')
def carrinho():

    itens_carrinho = obter_carrinho()
    return render_template('carrinho.html', livros_carrinho=itens_carrinho, total_carrinho=len(itens_carrinho))