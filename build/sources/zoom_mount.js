    const root = () => this.rootEl || (this.rootEl = document.querySelector('.s-mix'));
    const scaleK = () => { const r = root(); return r ? r.getBoundingClientRect().width / 2000 : 1; };
    this.clampXY = (z, px, py) => ({ px: Math.min(0, Math.max(2000 * (1 - z), px)), py: Math.min(0, Math.max(943 * (1 - z), py)) });
    this.zoomBy = (f, e) => {
      const st = this.state || {}; const z = st.z || 1;
      const nz = Math.min(5, Math.max(1, z * f));
      let cx = 1000, cy = 471.5;
      if (e && root()) { const r = root().getBoundingClientRect(), k = scaleK(); cx = (e.clientX - r.left) / k; cy = (e.clientY - r.top) / k - 60; }
      const px = st.px || 0, py = st.py || 0;
      this.setState({ z: nz, ...this.clampXY(nz, cx - (cx - px) * nz / z, cy - (cy - py) * nz / z) });
    };
    this.onSpace = (e) => {
      if (e.code !== 'Space') return;
      const t = e.target; if (t && /INPUT|TEXTAREA|SELECT/.test(t.tagName)) return;
      e.preventDefault();
      const ae = document.activeElement; if (ae && ae.tagName === 'BUTTON') ae.blur();
      const down = e.type === 'keydown';
      if (!!(this.state && this.state.space) !== down) this.setState({ space: down });
    };
    this.onDown = (e) => {
      const st = this.state || {};
      if (!(st.space || e.button === 1)) return;
      if (e.target && e.target.closest && e.target.closest('.zctl')) return;
      e.preventDefault(); e.stopPropagation();
      this.drag = { x: e.clientX, y: e.clientY, px: st.px || 0, py: st.py || 0, moved: false };
      this.setState({ dragging: true });
    };
    this.onMove = (e) => {
      const d = this.drag; if (!d) return;
      const k = scaleK(), dx = (e.clientX - d.x) / k, dy = (e.clientY - d.y) / k;
      if (Math.abs(dx) + Math.abs(dy) > 3) d.moved = true;
      this.setState(this.clampXY((this.state || {}).z || 1, d.px + dx, d.py + dy));
    };
    this.onUp = () => {
      if (!this.drag) return;
      this.justDragged = this.drag.moved; this.drag = null;
      this.setState({ dragging: false });
      setTimeout(() => { this.justDragged = false; }, 0);
    };
    this.onClickCap = (e) => {
      if (e.target && e.target.closest && e.target.closest('.zctl')) return;
      if (this.justDragged || (this.state && this.state.space)) { e.stopPropagation(); e.preventDefault(); }
    };
    this.onWheel = (e) => {
      const st = this.state || {}, z = st.z || 1;
      const unit = e.deltaMode === 1 ? 16 : (e.deltaMode === 2 ? 400 : 1);
      if (e.ctrlKey || e.metaKey) { e.preventDefault(); this.zoomBy(Math.exp(-e.deltaY * unit * 0.01), e); return; }
      if (z <= 1.001) return;
      const inScroll = e.target && e.target.closest && e.target.closest('.gpanel');
      if (inScroll) return;
      e.preventDefault();
      const k = scaleK();
      this.setState(this.clampXY(z, (st.px || 0) - e.deltaX * unit / k, (st.py || 0) - e.deltaY * unit / k));
    };
    this.onGesture = (e) => {
      e.preventDefault();
      if (e.type === 'gesturestart') { this.g0 = (this.state || {}).z || 1; return; }
      const z = (this.state || {}).z || 1;
      this.zoomBy((this.g0 || 1) * e.scale / z, e);
    };
    ['gesturestart', 'gesturechange', 'gestureend'].forEach(t => window.addEventListener(t, this.onGesture, { passive: false }));
    this.onBlur = () => { if (this.state && this.state.space) this.setState({ space: false }); };
    window.addEventListener('keydown', this.onSpace); window.addEventListener('keyup', this.onSpace);
    document.addEventListener('pointerdown', this.onDown, true);
    window.addEventListener('pointermove', this.onMove); window.addEventListener('pointerup', this.onUp);
    document.addEventListener('click', this.onClickCap, true);
    window.addEventListener('wheel', this.onWheel, { passive: false });
    window.addEventListener('blur', this.onBlur);
