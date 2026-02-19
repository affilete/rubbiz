(function () {
  'use strict';

  // AOS
  AOS.init({
    duration: 600,
    offset: 60,
    once: true,
    easing: 'ease-out-cubic'
  });

  // Данные кейсов для модалки (без названий заведений, цифры согласованы)
  var casesData = {
    trainer: {
      cat: 'Тренер',
      title: 'Персональные тренировки',
      task: 'Тренер терял до 15–20 заявок в месяц: клиенты писали в WhatsApp, в личку ВК и в общий чат — половина сообщений терялась или отвечалась с задержкой в 2–3 часа. Расписание велось в блокноте, отмены и переносы превращались в хаос.',
      done: 'Запустили бота с расписанием слотов, выбором типа тренировки и оплатой. Mini App — личный кабинет клиента: история посещений, напоминание за 2 часа, отмена в один тап. Тренер видит весь день в одном месте.',
      before: { value: '15–20', label: 'Потерянных заявок в месяц' },
      after: { value: '0', label: 'Все заявки в боте, конверсия в запись +40%' }
    },
    tutor: {
      cat: 'Репетитор',
      title: 'Онлайн-школа',
      task: 'Репетиторы тратили по 2–3 часа в день на переписку: «во сколько занятие?», «перенесите на завтра», «оплатила?». Родители путали расписание, до 25% уроков срывались из-за недопонимания.',
      done: 'Бот для записи на пробный урок, выбор предмета и преподавателя. Расписание в Mini App, автоматические напоминания за день и за час. Оплата пакетов в боте — репетитор видит оплату и занятость без лишних сообщений.',
      before: { value: '2–3 ч', label: 'Переписка в день на каждого репетитора' },
      after: { value: '15–20 мин', label: 'Только переносы и вопросы от родителей' }
    },
    barbershop: {
      cat: 'Барбершоп',
      title: 'Мужская стрижка',
      task: 'Запись только по телефону: в час пик линия занята, клиенты уходили к конкурентам. Админ вела 3 чата и таблицу в Google — до 35% записей дублировались или «терялись». Нет статистики: кто пришёл, кто не пришёл.',
      done: 'Бот с выбором барбера, услуги и времени. Клиент видит свободные слоты в реальном времени, оплата при записи или в салоне. Напоминание за 4 часа снизило no-show. Владелец видит загрузку по дням и мастерам.',
      before: { value: '35%', label: 'Дубли и потеря записей' },
      after: { value: '0%', label: 'Дубли устранены, заполняемость +28%, no-show −50%' }
    },
    beauty: {
      cat: 'Бьюти-мастер',
      title: 'Ногтевая студия',
      task: 'Три мастера — три чата. Клиентки писали «когда свободно?» и ждали ответа часами. Запись в общем чате тонула среди сообщений, 20–30% слотов простаивали из-за отмен в последний момент без предупреждения.',
      done: 'Единый бот: каталог услуг с ценами, выбор мастера и слота. Mini App — «мои записи» и кнопка «отменить» с правилом за 24 часа. Автонапоминания — клиентки приходят вовремя, окно заполнено на 90%+.',
      before: { value: '20–30%', label: 'Простой слотов из-за отмен' },
      after: { value: '&lt;5%', label: 'Простой слотов, заполняемость выросла на 40%' }
    },
    auto: {
      cat: 'Автомастерская',
      title: 'Автосервис',
      task: 'Заявки сыпались в звонки и в личку: «сделаете развал?», «сколько стоит?», «когда можно?». Менеджер не успевал — до 40% звонков пропускалось в час пик. Клиенты уезжали в другие сервисы. Нулевая история по машинам.',
      done: 'Бот: выбор услуги (шиномонтаж, развал, ремонт), загрузка фото диска/покрышки, выбор даты и времени. Заявка сразу в CRM с контактом и авто. Клиент получает статус «принято / в работе / готово» и счёт в Telegram.',
      before: { value: '40%', label: 'Пропущенных звонков в час пик' },
      after: { value: '0%', label: 'Заявки не теряются, повторных визитов +25%' }
    },
    phones: {
      cat: 'Ремонт телефонов',
      title: 'Ремонт и замена экранов',
      task: '«Сколько стоит замена экрана на iPhone 12?» — десятки одинаковых вопросов в день. Цены менялись, клиенты путали модели. Около 30% обращений не конвертировались в заявку: долгий ответ или нет прайса под рукой.',
      done: 'Бот: выбор бренда и модели → автоматическая цена и срок. Заявка с фото поломки и контактом уходит в систему. Клиент видит статус ремонта и получает уведомление «готово». Прайс всегда актуален в одном месте.',
      before: { value: '30%', label: 'Обращений без конверсии в заявку (70% конверсия)' },
      after: { value: '&lt;10%', label: 'Не конвертируют; заявок на 30% больше при том же трафике' }
    }
  };

  var modal = document.getElementById('caseModal');
  var modalContent = document.getElementById('modalContent');
  var modalClose = document.getElementById('modalClose');

  function openModal(key) {
    var data = casesData[key];
    if (!data) return;
    modalContent.innerHTML =
      '<span class="case-cat">' + data.cat + '</span>' +
      '<h3>' + data.title + '</h3>' +
      '<p><strong>Задача:</strong> ' + data.task + '</p>' +
      '<p><strong>Что сделали:</strong> ' + data.done + '</p>' +
      '<div class="metrics">' +
        '<div class="metric-box"><strong>До</strong><br><span>' + data.before.label + '</span><br><strong>' + data.before.value + '</strong></div>' +
        '<div class="metric-box after"><strong>После</strong><br><span>' + data.after.label + '</span><br><strong>' + data.after.value + '</strong></div>' +
      '</div>';
    modal.setAttribute('aria-hidden', 'false');
    modal.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }

  function closeModal() {
    modal.classList.remove('is-open');
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('.case-card').forEach(function (card) {
    card.addEventListener('click', function () {
      var key = card.getAttribute('data-case');
      if (key) openModal(key);
    });
  });

  if (modalClose) modalClose.addEventListener('click', closeModal);
  if (modal) {
    modal.addEventListener('click', function (e) {
      if (e.target === modal) closeModal();
    });
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && modal && modal.classList.contains('is-open')) closeModal();
  });
})();
