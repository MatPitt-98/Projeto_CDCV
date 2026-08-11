"use strict";

(function configurarTema() {
  const raiz = document.documentElement;
  const botao = document.querySelector("#theme-toggle");
  const chave = "cdcv-tema";

  if (!botao) return;

  let tema = null;
  try {
    tema = window.localStorage.getItem(chave);
  } catch (erro) {
    tema = null;
  }

  const escuro = tema === "escuro" || (tema === null && window.matchMedia("(prefers-color-scheme: dark)").matches);
  atualizarTema(escuro);

  botao.addEventListener("click", function () {
    atualizarTema(!raiz.classList.contains("dark-mode"));
  });

  function atualizarTema(usarEscuro) {
    raiz.classList.toggle("dark-mode", usarEscuro);
    botao.setAttribute("aria-pressed", String(usarEscuro));
    botao.querySelector("[data-theme-label]").textContent = usarEscuro ? "Modo claro" : "Modo escuro";
    try {
      window.localStorage.setItem(chave, usarEscuro ? "escuro" : "claro");
    } catch (erro) {
      // O tema continua funcionando mesmo quando o navegador bloqueia armazenamento.
    }
  }
})();

(function configurarMascaras() {
  const campoData = document.querySelector('[data-mask="data"]');
  if (!campoData) return;

  function formatarData(valor) {
    const numeros = valor.replace(/\D/g, "").slice(0, 8);
    if (numeros.length <= 2) return numeros;
    if (numeros.length <= 4) return `${numeros.slice(0, 2)}/${numeros.slice(2)}`;
    return `${numeros.slice(0, 2)}/${numeros.slice(2, 4)}/${numeros.slice(4)}`;
  }

  campoData.value = formatarData(campoData.value);
  campoData.addEventListener("input", function () {
    const posicaoAnterior = campoData.selectionStart;
    const valorFormatado = formatarData(campoData.value);
    campoData.value = valorFormatado;
    if (posicaoAnterior !== null) {
      campoData.setSelectionRange(valorFormatado.length, valorFormatado.length);
    }
  });
})();

(function configurarAvisoCapsLock() {
  const aviso = document.querySelector("#caps-lock-warning");
  const seletorCampoTexto = 'input[type="text"], input[type="password"], input[type="email"], input[type="tel"], input[type="search"], input:not([type])';
  if (!aviso) return;

  function campoDeTexto(elemento) {
    return elemento instanceof HTMLInputElement && elemento.matches(seletorCampoTexto);
  }

  function atualizarAviso(evento) {
    if (campoDeTexto(evento.target) && typeof evento.getModifierState === "function") {
      aviso.hidden = !evento.getModifierState("CapsLock");
    }
  }

  document.addEventListener("keydown", atualizarAviso);
  document.addEventListener("keyup", atualizarAviso);
  document.addEventListener("focusout", function (evento) {
    if (campoDeTexto(evento.target)) aviso.hidden = true;
  });
})();

(function configurarCadastroPorVoz() {
  const formulario = document.querySelector("#voice-form");
  if (!formulario) return;

  const campos = Array.from(document.querySelectorAll("[data-voice-field]"));
  const status = document.querySelector("#speech-status");
  const erro = document.querySelector("#speech-error");
  const fallback = document.querySelector("#speech-fallback");
  const botaoEnviar = document.querySelector("#voice-submit");
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  let indice = 0;
  let tentativasFalhas = 0;
  let reconhecimento = null;

  fallback.hidden = true;

  if (!SpeechRecognition) {
    mostrarErro("Este navegador não oferece reconhecimento de voz. Você pode continuar digitando.");
    fallback.hidden = false;
    return;
  }

  function campoAtual() {
    return campos[indice];
  }

  function mostrarErro(mensagem) {
    erro.textContent = mensagem;
    erro.hidden = false;
    status.textContent = mensagem;
  }

  function limparErro() {
    erro.hidden = true;
    erro.textContent = "";
  }

  const numeros = {
    zero: 0, um: 1, dois: 2, três: 3, tres: 3, quatro: 4, cinco: 5,
    seis: 6, sete: 7, oito: 8, nove: 9, dez: 10, onze: 11, doze: 12,
    treze: 13, quatorze: 14, catorze: 14, quinze: 15, dezesseis: 16,
    dezessete: 17, dezoito: 18, dezenove: 19,
  };
  const dezenas = { vinte: 20, trinta: 30, quarenta: 40, cinquenta: 50, sessenta: 60, setenta: 70, oitenta: 80, noventa: 90 };
  const centenas = { cem: 100, cento: 100, duzentos: 200, trezentos: 300, quatrocentos: 400, quinhentos: 500, seiscentos: 600, setecentos: 700, oitocentos: 800, novecentos: 900 };
  const meses = { janeiro: "01", fevereiro: "02", marco: "03", março: "03", abril: "04", maio: "05", junho: "06", julho: "07", agosto: "08", setembro: "09", outubro: "10", novembro: "11", dezembro: "12" };

  function semAcentos(valor) {
    return valor.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }

  function lerNumeroExtenso(partes) {
    let total = 0;
    let atual = 0;
    partes.forEach((parte) => {
      if (parte === "e" || parte === "de") return;
      if (/^\d+$/.test(parte)) {
        atual += Number(parte);
        return;
      }
      if (numeros[parte] !== undefined) atual += numeros[parte];
      else if (dezenas[parte] !== undefined) atual += dezenas[parte];
      else if (centenas[parte] !== undefined) atual += centenas[parte];
      else if (parte === "mil") {
        total += (atual || 1) * 1000;
        atual = 0;
      }
    });
    return total + atual;
  }

  function normalizarDigitos(texto) {
    const partes = semAcentos(texto.toLowerCase()).replace(/[^a-z0-9\s]/g, " ").split(/\s+/).filter(Boolean);
    const apenasDigitos = partes.every((parte) => /^\d+$/.test(parte) || (numeros[parte] !== undefined && numeros[parte] < 10));
    if (apenasDigitos) return partes.map((parte) => /^\d+$/.test(parte) ? parte : String(numeros[parte])).join("");
    const valor = lerNumeroExtenso(partes);
    return valor ? String(valor) : texto.replace(/\D/g, "");
  }

  function normalizarData(texto) {
    const limpo = semAcentos(texto.toLowerCase())
      .replace(/\b(do|da)\b/g, "de")
      .replace(/\bbarra\b/g, "/");
    const partesComBarra = limpo.split(/\s*\/\s*/).filter(Boolean);
    const mesFalado = Object.keys(meses).find((mes) => limpo.includes(mes));
    if (partesComBarra.length === 3) {
      const dia = lerNumeroExtenso(partesComBarra[0].trim().split(/\s+/));
      const mes = lerNumeroExtenso(partesComBarra[1].trim().split(/\s+/));
      const ano = lerNumeroExtenso(partesComBarra[2].trim().split(/\s+/));
      if (dia && mes && ano) return `${String(dia).padStart(2, "0")}/${String(mes).padStart(2, "0")}/${String(ano).padStart(4, "0")}`;
    }
    const partes = limpo.split(/\s+de\s+/);
    if (partes.length >= 3) {
      const dia = lerNumeroExtenso(partes[0].split(/\s+/));
      const mes = mesFalado ? Number(meses[mesFalado]) : lerNumeroExtenso(partes[1].split(/\s+/));
      const ano = lerNumeroExtenso(partes[partes.length - 1].split(/\s+/));
      if (dia && mes && ano) return `${String(dia).padStart(2, "0")}/${String(mes).padStart(2, "0")}/${String(ano).padStart(4, "0")}`;
    }
    const digitos = normalizarDigitos(texto);
    if (digitos.length === 8) return `${digitos.slice(0, 2)}/${digitos.slice(2, 4)}/${digitos.slice(4)}`;
    return texto;
  }

  function normalizarEmail(texto) {
    return semAcentos(texto.toLowerCase())
      .replace(/\s+(arroba|at)\s+/g, "@")
      .replace(/\s+(ponto|dot)\s+/g, ".")
      .replace(/\s+(hifen|traco|traço)\s+/g, "-")
      .replace(/\s+(sublinhado|underline)\s+/g, "_")
      .replace(/\s*([@._-])\s*/g, "$1")
      .replace(/\s+/g, "");
  }

  function normalizarTranscricao(nomeCampo, texto) {
    if (nomeCampo === "data_nascimento") return normalizarData(texto);
    if (nomeCampo === "cpf" || nomeCampo === "telefone") return normalizarDigitos(texto);
    if (nomeCampo === "email") return normalizarEmail(texto);
    return texto;
  }

  function prepararCampo() {
    campos.forEach((campo, posicao) => {
      campo.hidden = posicao !== indice;
    });
    const campo = campoAtual();
    campo.querySelector("input").focus();
    campo.querySelector(".voice-confirm").hidden = true;
    campo.querySelector(".voice-correct").hidden = true;
    botaoEnviar.disabled = indice !== campos.length - 1;
    campo.querySelector(".speech-start").hidden = false;
    status.textContent = `Campo ${indice + 1} de ${campos.length}. Toque em “Ouvir” para responder.`;
  }

  campos.forEach((campo) => {
    campo.querySelector(".speech-start").addEventListener("click", function () {
      limparErro();
      const botaoOuvir = campo.querySelector(".speech-start");
      reconhecimento = new SpeechRecognition();
      reconhecimento.lang = formulario.dataset.speechLang || "pt-BR";
      reconhecimento.continuous = false;
      reconhecimento.interimResults = false;
      reconhecimento.onstart = () => { status.textContent = "Estou ouvindo..."; botaoOuvir.disabled = true; };
      reconhecimento.onresult = (evento) => {
        const texto = evento.results[0][0].transcript.trim();
        const input = campo.querySelector("input");
        input.value = normalizarTranscricao(input.name, texto);
        campo.querySelector(".voice-confirm").hidden = false;
        campo.querySelector(".voice-correct").hidden = false;
        status.textContent = `Entendi: ${input.value}. Confirme ou corrija.`;
        tentativasFalhas = 0;
      };
      reconhecimento.onerror = () => {
        tentativasFalhas += 1;
        mostrarErro("Não consegui entender. Por favor, repita.");
        if (tentativasFalhas >= 3) {
          fallback.hidden = false;
          mostrarErro("Estamos tendo dificuldade para reconhecer sua resposta. Você pode continuar digitando.");
        }
      };
      reconhecimento.onend = () => { botaoOuvir.disabled = false; };
      reconhecimento.start();
    });

    campo.querySelector(".voice-confirm").addEventListener("click", function () {
      if (!campo.querySelector("input").value.trim()) {
        mostrarErro("Fale ou digite uma resposta antes de confirmar.");
        return;
      }
      indice += 1;
      if (indice < campos.length) prepararCampo();
      else {
        botaoEnviar.disabled = false;
        botaoEnviar.focus();
        status.textContent = "Todos os dados foram reconhecidos. Revise o cadastro antes de confirmar.";
      }
    });
    campo.querySelector(".voice-correct").addEventListener("click", function () {
      campo.querySelector("input").focus();
      campo.querySelector(".voice-confirm").hidden = true;
      campo.querySelector(".voice-correct").hidden = true;
      status.textContent = "Corrija o texto ou toque em “Ouvir” para repetir.";
    });
  });
})();
