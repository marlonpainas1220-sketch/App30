// Gerador de Fofocas TikTok - JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const generateBtn = document.getElementById('generate-btn');
    const gossipCountInput = document.getElementById('gossip-count');
    const resultsDiv = document.getElementById('results');
    const loadingDiv = document.getElementById('loading');

    // Event listener para o botão de gerar
    generateBtn.addEventListener('click', generateGossips);

    // Permitir gerar com Enter no input
    gossipCountInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            generateGossips();
        }
    });

    // Função principal para gerar fofocas
    async function generateGossips() {
        const count = parseInt(gossipCountInput.value) || 3;
        
        // Validação
        if (count < 1 || count > 10) {
            alert('Por favor, escolha entre 1 e 10 fofocas!');
            return;
        }

        // Mostrar loading
        loadingDiv.style.display = 'block';
        resultsDiv.innerHTML = '';
        generateBtn.disabled = true;

        try {
            // Fazer requisição para a API
            const response = await fetch(`/generate?count=${count}`);
            const data = await response.json();

            if (data.success) {
                displayGossips(data.gossips);
            } else {
                throw new Error('Erro ao gerar fofocas');
            }
        } catch (error) {
            console.error('Erro:', error);
            resultsDiv.innerHTML = `
                <div class="gossip-card" style="background: #fee; border-left: 5px solid #e53e3e;">
                    <p style="color: #c53030;">❌ Ops! Ocorreu um erro ao gerar as fofocas. Tente novamente!</p>
                </div>
            `;
        } finally {
            // Esconder loading
            loadingDiv.style.display = 'none';
            generateBtn.disabled = false;
        }
    }

    // Função para exibir as fofocas
    function displayGossips(gossips) {
        resultsDiv.innerHTML = '';

        gossips.forEach((gossip, index) => {
            const gossipCard = createGossipCard(gossip, index + 1);
            resultsDiv.appendChild(gossipCard);
        });

        // Scroll suave para os resultados
        resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    // Função para criar um card de fofoca
    function createGossipCard(gossip, number) {
        const card = document.createElement('div');
        card.className = 'gossip-card';
        
        // Escape HTML to prevent XSS
        const escapedGossip = gossip
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#039;');
        
        card.innerHTML = `
            <span class="gossip-number">Fofoca #${number}</span>
            <p class="gossip-text">${escapedGossip}</p>
            <div class="gossip-actions">
                <button class="btn-copy" data-gossip="${escapedGossip}">
                    📋 Copiar
                </button>
            </div>
        `;

        // Add event listener for copy button
        const copyBtn = card.querySelector('.btn-copy');
        copyBtn.addEventListener('click', function() {
            const text = this.getAttribute('data-gossip')
                .replace(/&amp;/g, '&')
                .replace(/&lt;/g, '<')
                .replace(/&gt;/g, '>')
                .replace(/&quot;/g, '"')
                .replace(/&#039;/g, "'");
            copyToClipboard(this, text);
        });

        return card;
    }
});

// Função global para copiar texto
async function copyToClipboard(button, text) {
    try {
        // Try modern Clipboard API first
        if (navigator.clipboard && navigator.clipboard.writeText) {
            await navigator.clipboard.writeText(text);
            showCopySuccess(button);
        } else {
            // Fallback for older browsers
            const textarea = document.createElement('textarea');
            textarea.value = text;
            textarea.style.position = 'fixed';
            textarea.style.opacity = '0';
            document.body.appendChild(textarea);
            
            textarea.select();
            textarea.setSelectionRange(0, 99999); // Para mobile
            
            const successful = document.execCommand('copy');
            document.body.removeChild(textarea);
            
            if (successful) {
                showCopySuccess(button);
            } else {
                throw new Error('Copy command failed');
            }
        }
    } catch (err) {
        console.error('Erro ao copiar:', err);
        alert('Não foi possível copiar. Tente selecionar o texto manualmente.');
    }
}

// Função para mostrar feedback de cópia bem-sucedida
function showCopySuccess(button) {
    const originalText = button.innerHTML;
    button.innerHTML = '✅ Copiado!';
    button.classList.add('copied');
    
    setTimeout(() => {
        button.innerHTML = originalText;
        button.classList.remove('copied');
    }, 2000);
}

// Adicionar animação suave aos elementos quando aparecem
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observar cards quando são adicionados
const mutationObserver = new MutationObserver(function(mutations) {
    mutations.forEach(function(mutation) {
        mutation.addedNodes.forEach(function(node) {
            if (node.classList && node.classList.contains('gossip-card')) {
                observer.observe(node);
            }
        });
    });
});

mutationObserver.observe(document.getElementById('results'), {
    childList: true
});
