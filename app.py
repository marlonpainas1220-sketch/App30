"""
Gerador de Conteúdo para Página de Fofocas no TikTok
Web app simples para gerar conteúdo de fofocas
"""
import os
import random
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Templates de fofocas
GOSSIP_TEMPLATES = [
    "🔥 BOMBA! {celebrity1} foi visto(a) com {celebrity2} em {location}! O que será que está rolando? 👀",
    "😱 CHOCANTE: {celebrity1} confirmou o término com {celebrity2}! Os fãs estão devastados! 💔",
    "✨ EXCLUSIVO: {celebrity1} está preparando algo GRANDE! Será que vem {project} por aí? 🎬",
    "🎭 POLÊMICA! {celebrity1} causou ao fazer {action} em {location}! A internet não perdoa! 😤",
    "💍 CASOU! {celebrity1} e {celebrity2} disseram SIM! Casamento secreto em {location}! 🥰",
    "🎉 FESTA BOMBOU! {celebrity1} reuniu famosos em {location}! Veja quem estava lá! 🍾",
    "👶 GRAVIDEZ? {celebrity1} apareceu com barriguinha suspeita em {location}! Será? 🤰",
    "💰 FORTUNA! {celebrity1} comprou {item} avaliado em milhões! Luxo total! 💎",
    "🎤 TRETA: {celebrity1} detonou {celebrity2} nas redes! A resposta veio forte! 🔥",
    "✈️ VIAGEM DOS SONHOS: {celebrity1} curtindo {location}! Que inveja! 🏖️",
    "📸 FLAGRA! {celebrity1} foi fotografado(a) {action}! Fotos exclusivas! 📷",
    "🎵 MÚSICA NOVA: {celebrity1} soltou {project} e já está bombando! Top! 🎶",
    "💔 SEPARAÇÃO: Depois de {years} anos, {celebrity1} e {celebrity2} terminaram! 😢",
    "🌟 TRANSFORMAÇÃO: {celebrity1} apareceu irreconhecível em {location}! Mudou tudo! ✨",
    "🎬 PROJETO NOVO: {celebrity1} confirmado em {project}! Vai bombar! 🎥",
]

# Listas de elementos para preencher os templates
CELEBRITIES = [
    "Anitta", "Bruna Marquezine", "Neymar", "Bianca Andrade", "Virginia Fonseca",
    "Zé Felipe", "Ludmilla", "Brunna Gonçalves", "Whindersson Nunes", "Luisa Sonza",
    "Vitão", "Juliette", "Gil do Vigor", "Jade Picon", "Paulo André", "Pedro Sampaio",
    "MC Daniel", "Kevinho", "Larissa Manoela", "André Luiz Frambach", "Gkay",
    "Carlinhos Maia", "Lucas Guedez", "Tirullipa", "Thaynara OG", "Maisa Silva"
]

LOCATIONS = [
    "Dubai", "Miami", "Paris", "Ibiza", "Maldivas", "Nova York", "Los Angeles",
    "São Paulo", "Rio de Janeiro", "Fernando de Noronha", "Trancoso", "Angra dos Reis",
    "Bahamas", "Grécia", "Itália", "Cancún", "Londres", "Tóquio", "Barcelona", "Mykonos"
]

ACTIONS = [
    "postar indireta nas redes", "fazer festa particular", "dançar ao vivo",
    "dar declaração polêmica", "fazer pegadinha", "lançar música",
    "abrir o jogo sobre o relacionamento", "revelar segredos", "fazer discurso emocionante",
    "dançar com fãs", "fazer surpresa", "aparecer em evento exclusivo"
]

PROJECTS = [
    "música nova", "filme", "série", "reality show", "programa de TV",
    "parceria internacional", "marca própria", "documentário", "podcast",
    "turnê mundial", "álbum novo", "livro", "aplicativo", "linha de produtos"
]

ITEMS = [
    "mansão", "jatinho particular", "iate de luxo", "carro importado",
    "coleção de joias", "relógio exclusivo", "bolsa de grife", "ilha particular",
    "apartamento em cobertura", "fazenda", "helicóptero", "obra de arte"
]

YEARS = ["2", "3", "4", "5", "6", "7", "8", "10"]


def generate_gossip():
    """Gera uma fofoca aleatória"""
    template = random.choice(GOSSIP_TEMPLATES)
    
    # Seleciona celebridades diferentes para evitar repetição
    celebs = random.sample(CELEBRITIES, 2)
    
    gossip = template.format(
        celebrity1=celebs[0],
        celebrity2=celebs[1],
        location=random.choice(LOCATIONS),
        action=random.choice(ACTIONS),
        project=random.choice(PROJECTS),
        item=random.choice(ITEMS),
        years=random.choice(YEARS)
    )
    
    return gossip


@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')


@app.route('/generate', methods=['GET'])
def generate():
    """API endpoint para gerar fofocas"""
    count = request.args.get('count', 1, type=int)
    count = min(count, 10)  # Máximo de 10 fofocas por vez
    
    gossips = [generate_gossip() for _ in range(count)]
    
    return jsonify({
        'success': True,
        'gossips': gossips,
        'count': len(gossips)
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
