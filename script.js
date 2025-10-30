// Navegação entre meses
document.addEventListener('DOMContentLoaded', function() {
    const navButtons = document.querySelectorAll('.nav-btn');
    const sections = document.querySelectorAll('.month-section');

    navButtons.forEach(button => {
        button.addEventListener('click', function() {
            const targetMonth = this.getAttribute('data-month');

            // Remove active class de todos os botões
            navButtons.forEach(btn => btn.classList.remove('active'));
            
            // Adiciona active class ao botão clicado
            this.classList.add('active');

            // Esconde todas as seções
            sections.forEach(section => section.classList.remove('active'));

            // Mostra a seção correspondente
            let targetSection;
            if (targetMonth === 'summary') {
                targetSection = document.getElementById('summary');
            } else {
                targetSection = document.getElementById(`month-${targetMonth}`);
            }

            if (targetSection) {
                targetSection.classList.add('active');
                
                // Scroll suave para o topo
                window.scrollTo({
                    top: 0,
                    behavior: 'smooth'
                });
            }
        });
    });

    // Salvar estado dos checkboxes no localStorage
    const checkboxes = document.querySelectorAll('input[type="checkbox"]');
    
    // Carregar estado salvo
    checkboxes.forEach((checkbox, index) => {
        const savedState = localStorage.getItem(`checkbox_${index}`);
        if (savedState === 'true') {
            checkbox.checked = true;
        }

        // Salvar quando mudar
        checkbox.addEventListener('change', function() {
            localStorage.setItem(`checkbox_${index}`, this.checked);
            updateProgress();
        });
    });

    // Função para atualizar o progresso
    function updateProgress() {
        const totalCheckboxes = checkboxes.length;
        const checkedCheckboxes = document.querySelectorAll('input[type="checkbox"]:checked').length;
        const percentage = Math.round((checkedCheckboxes / totalCheckboxes) * 100);
        
        console.log(`Progresso: ${percentage}% (${checkedCheckboxes}/${totalCheckboxes})`);
        
        // Você pode adicionar uma barra de progresso visual aqui se quiser
    }

    // Adicionar atalhos de teclado
    document.addEventListener('keydown', function(e) {
        if (e.key >= '1' && e.key <= '3') {
            const monthButton = document.querySelector(`.nav-btn[data-month="${e.key}"]`);
            if (monthButton) {
                monthButton.click();
            }
        } else if (e.key === '4' || e.key.toLowerCase() === 's') {
            const summaryButton = document.querySelector('.nav-btn[data-month="summary"]');
            if (summaryButton) {
                summaryButton.click();
            }
        }
    });

    // Adicionar tooltip para atalhos
    navButtons.forEach(button => {
        const month = button.getAttribute('data-month');
        let tooltip = '';
        if (month === '1' || month === '2' || month === '3') {
            tooltip = `Atalho: Tecla ${month}`;
        } else if (month === 'summary') {
            tooltip = 'Atalho: Tecla S ou 4';
        }
        button.setAttribute('title', tooltip);
    });

    // Animação suave para checkboxes
    checkboxes.forEach(checkbox => {
        checkbox.addEventListener('change', function() {
            if (this.checked) {
                const li = this.closest('li');
                if (li) {
                    li.style.transition = 'all 0.3s ease';
                    li.style.opacity = '0.7';
                    li.style.textDecoration = 'line-through';
                }
            } else {
                const li = this.closest('li');
                if (li) {
                    li.style.opacity = '1';
                    li.style.textDecoration = 'none';
                }
            }
        });

        // Aplicar estilo inicial para checkboxes marcados
        if (checkbox.checked) {
            const li = checkbox.closest('li');
            if (li) {
                li.style.opacity = '0.7';
                li.style.textDecoration = 'line-through';
            }
        }
    });

    // Mensagem de boas-vindas
    console.log(`
    ╔════════════════════════════════════════╗
    ║  📚 Cronograma de Estudos - 3 Meses  ║
    ║                                        ║
    ║  Atalhos:                             ║
    ║  • Tecla 1: Mês 1                     ║
    ║  • Tecla 2: Mês 2                     ║
    ║  • Tecla 3: Mês 3                     ║
    ║  • Tecla S ou 4: Resumo               ║
    ║                                        ║
    ║  💪 Boa sorte nos estudos!            ║
    ╚════════════════════════════════════════╝
    `);

    // Calcular progresso inicial
    updateProgress();
});

// Adicionar botão "Voltar ao topo" quando rolar
window.addEventListener('scroll', function() {
    const scrollTop = document.documentElement.scrollTop || document.body.scrollTop;
    
    // Criar botão se não existir
    let backToTopButton = document.getElementById('back-to-top');
    if (!backToTopButton) {
        backToTopButton = document.createElement('button');
        backToTopButton.id = 'back-to-top';
        backToTopButton.innerHTML = '↑';
        backToTopButton.style.cssText = `
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background-color: var(--primary-color);
            color: white;
            border: none;
            font-size: 24px;
            cursor: pointer;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            transition: all 0.3s ease;
            z-index: 1000;
            display: none;
        `;
        
        backToTopButton.addEventListener('click', function() {
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
        
        backToTopButton.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.1)';
        });
        
        backToTopButton.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
        
        document.body.appendChild(backToTopButton);
    }
    
    // Mostrar/ocultar botão baseado no scroll
    if (scrollTop > 300) {
        backToTopButton.style.display = 'block';
    } else {
        backToTopButton.style.display = 'none';
    }
});

