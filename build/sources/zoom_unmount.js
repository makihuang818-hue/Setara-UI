    window.removeEventListener('keydown', this.onSpace); window.removeEventListener('keyup', this.onSpace);
    document.removeEventListener('pointerdown', this.onDown, true);
    window.removeEventListener('pointermove', this.onMove); window.removeEventListener('pointerup', this.onUp);
    document.removeEventListener('click', this.onClickCap, true);
    window.removeEventListener('wheel', this.onWheel); window.removeEventListener('blur', this.onBlur);
    ['gesturestart', 'gesturechange', 'gestureend'].forEach(t => window.removeEventListener(t, this.onGesture));
