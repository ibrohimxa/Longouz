/* v273: til tizimi olib tashlandi. Telefonda eski (keshlangan) sahifa qolgan bo'lsa — tozalab, yangisini ochadi. */
(function () {
  var had = /(?:^|; )lz_lang=/.test(document.cookie);
  document.cookie = "lz_lang=; path=/; max-age=0";
  document.documentElement.classList.remove("lz-i18n-wait");
  try { Object.keys(localStorage).forEach(function (k) { if (k.indexOf("lz_i18n") === 0) localStorage.removeItem(k); }); } catch (e) {}
  if (had) { try { if (!sessionStorage.getItem("lz_i18n_gone")) { sessionStorage.setItem("lz_i18n_gone", "1"); location.reload(); } } catch (e) {} }
})();
