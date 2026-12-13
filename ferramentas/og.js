// Copia a ilustração e os símbolos da ementa para a imagem de compartilhamento.
fetch('../ementa/index.html').then(function (r) { return r.text(); }).then(function (t) {
  var d = new DOMParser().parseFromString(t, 'text/html');
  document.body.appendChild(document.importNode(d.querySelector('.simbolos'), true));
  document.getElementById('arte').appendChild(document.importNode(d.querySelector('.heroi-arte'), true));
  document.fonts.ready.then(function () { document.body.setAttribute('data-pronto', ''); });
});
