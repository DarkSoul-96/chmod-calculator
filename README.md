# chmod-calculator — never guess file permissions again, EN/AR

[![CI](https://github.com/DarkSoul-96/chmod-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/DarkSoul-96/chmod-calculator/actions/workflows/ci.yml)

**Convert chmod permissions between octal (755), rwx (rwxr-xr-x) and plain language — offline, no dependencies.**
**حوّل صلاحيات chmod بين الرقم (755) والحروف (rwxr-xr-x) والشرح البسيط — أوفلاين ومن غير مكتبات.**

## Try it | جرّبها

```bash
python3 chmod_calculator.py 755
# rwxr-xr-x
# owner: read, write, execute | المالك: rwx
# ...

python3 chmod_calculator.py rwxr-xr-x
# 755
```

## Tests

```bash
python3 -m pytest tests/ -q
```

## Transparency | الشفافية

Built with AI assistance and published under Mohamed's (Dark Soul) supervision and review — not hand-written by him, and never claimed otherwise.
اتعملت بمساعدة الذكاء الاصطناعي واتنشرت تحت إشراف محمد (Dark Soul) ومراجعته — مش مكتوبة بإيده ومش بندّعي غير كده.

MIT License. ⭐ If it helped you, a star helps other learners find it.
