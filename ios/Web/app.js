// アプリ版だけの「このアプリについて」。プライバシーの説明は App Store の決まりで アプリの中にも いる。
(() => {
  const title = document.getElementById('title');
  const open = document.createElement('button');
  open.id = 'aboutBtn';
  open.type = 'button';
  open.textContent = 'このアプリについて';
  title.append(open);

  const about = document.createElement('div');
  about.id = 'about';
  about.hidden = true;
  about.innerHTML = `
    <h2>プライバシー</h2>
    <p>「ボクが釣ったらママが売る。」は、あなたの情報を集めません。</p>
    <p>名前・メールアドレス・位置情報などを聞くことも、どこかへ送ることもありません。広告も、利用状況の分析もありません。インターネットにつながなくても遊べます。</p>
    <p>ずかんなどのセーブは、この iPhone の中だけに保存されます。アプリを消すと、セーブも消えます。</p>
    <h2>つかっているフォント</h2>
    <pre></pre>
    <button class="btn win" type="button">とじる</button>`;
  document.body.append(about);
  // ゲームの操作（歩く・投げる）に とどかないように する
  for (const t of ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove'])
    about.addEventListener(t, e => e.stopPropagation());

  open.onclick = async () => {
    about.hidden = false;
    about.scrollTop = 0;
    const pre = about.querySelector('pre');
    if (!pre.textContent) pre.textContent = await (await fetch('fonts/OFL.txt')).text();
  };
  about.querySelector('button').onclick = () => { about.hidden = true; };
})();
