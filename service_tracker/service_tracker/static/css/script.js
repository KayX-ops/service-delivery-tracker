// script.js — CityMender SA Prototype
// HCI Principle – Efficiency: category buttons + Use My Location = fewer taps

document.addEventListener('DOMContentLoaded', function () {

  // --- Category button selection ---
  // HCI: Learnability – clicking a button selects the hidden radio input
  document.querySelectorAll('.category-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      document.querySelectorAll('.category-btn').forEach(function (b) {
        b.classList.remove('selected');
      });
      btn.classList.add('selected');
      btn.querySelector('input[type=radio]').checked = true;
    });
  });

  // --- "Use My Location" simulation ---
  // HCI: Efficiency (Thabo) — one tap to capture location
  // Retains CityMenderSA's location feature; improves UX with inline fill
  var locBtn   = document.getElementById('btn-locate');
  var locInput = document.getElementById('id_location_text');

  if (locBtn && locInput) {
    locBtn.addEventListener('click', function () {
      locBtn.textContent = '⏳ Detecting…';
      locBtn.disabled = true;

      if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
          function (pos) {
            var lat = pos.coords.latitude.toFixed(5);
            var lng = pos.coords.longitude.toFixed(5);
            locInput.value = 'GPS: ' + lat + ', ' + lng;
            locBtn.textContent = '✅ Location Set';
          },
          function () {
            // Fallback for sandbox / denied permission
            locInput.value = 'Kimberley, Northern Cape (simulated)';
            locBtn.textContent = '✅ Location Set';
          },
          { timeout: 6000 }
        );
      } else {
        locInput.value = 'Kimberley, Northern Cape (simulated)';
        locBtn.textContent = '✅ Location Set';
      }
    });
  }

  // --- Auto-uppercase reference number input ---
  // HCI: Learnability – ref numbers are always uppercase (CM-XXXXXX)
  var refInput = document.querySelector('input[name="reference_number"]');
  if (refInput) {
    refInput.addEventListener('input', function () {
      var pos = this.selectionStart;
      this.value = this.value.toUpperCase();
      this.setSelectionRange(pos, pos);
    });
  }

  // --- Pre-fill ref from URL query param (from confirm page link) ---
  // HCI: Efficiency – clicking "View Progress" auto-fills the ref
  var params = new URLSearchParams(window.location.search);
  var ref = params.get('ref');
  if (ref && refInput) {
    refInput.value = ref.toUpperCase();
    // Auto-submit if pre-filled
    var trackForm = refInput.closest('form');
    if (trackForm) trackForm.submit();
  }

});
