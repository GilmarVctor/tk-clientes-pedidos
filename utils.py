import re

def validar_nome(nome):
    """Valida se o nome não está vazio e tem um tamanho razoável."""
    if not nome or len(nome.strip()) < 3:
        return False, "O nome deve ter pelo menos 3 caracteres."
    return True, ""

def validar_email(email):
    """Valida o formato do e-mail."""
    if not email:
        return True, "" # E-mail é opcional
    
    # Regex simples para validação de e-mail
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.fullmatch(regex, email):
        return True, ""
    return False, "Formato de e-mail inválido."

def validar_telefone(telefone):
    """Valida o formato do telefone (aceita apenas dígitos e caracteres comuns de formatação)."""
    if not telefone:
        return True, "" # Telefone é opcional

    # Remove caracteres não-numéricos para uma validação mais simples
    apenas_digitos = re.sub(r'\D', '', telefone)
    
    # Validação básica: deve ter entre 8 e 15 dígitos (para cobrir fixo, celular, e códigos de país)
    if 8 <= len(apenas_digitos) <= 15:
        return True, ""
    return False, "Telefone inválido. Deve conter entre 8 e 15 dígitos."

def validar_numero(valor, nome_campo):
    """Valida se o valor é um número (float) e se é positivo."""
    try:
        num = float(valor)
        if num < 0:
            return False, f"O campo '{nome_campo}' deve ser um valor positivo."
        return True, ""
    except ValueError:
        return False, f"O campo '{nome_campo}' deve ser um número válido."

def validar_inteiro(valor, nome_campo):
    """Valida se o valor é um número inteiro e se é positivo."""
    try:
        # Tenta converter para float primeiro para aceitar strings como "10.0"
        num = int(float(valor)) 
        if num <= 0:
            return False, f"O campo '{nome_campo}' deve ser um número inteiro positivo."
        return True, ""
    except ValueError:
        return False, f"O campo '{nome_campo}' deve ser um número inteiro válido."

