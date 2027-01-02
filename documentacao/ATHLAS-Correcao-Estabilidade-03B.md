# ATHLAS — Estabilidade 03B

Em **Central DEV → Personagem → Armaduras → Ajustes visuais das peças**, escolha o conjunto e o espaço. A Máscara do Golem usa apenas o capacete. Selecionar uma peça não muda o equipamento. Para ver o ajuste no personagem, vista a peça em **Combinar peças**.

- Posição em metros, rotação em graus e escala uniforme atuam nos eixos locais de cada segmento. **Mostrar peça** alterna a inspeção sem desequipar.
- No protagonista Mixamo, o seletor de osso muda o encaixe do tronco, antebraço, quadril ou pé. Os demais segmentos preservam sua articulação. Capacetes e máscara seguem a cabeça.
- Os GLBs completos de Cristal e Slime permanecem inteiros em 5/5. Para ajustar a representação modular, troque uma das outras peças.
- **Restaurar esta peça** e **Restaurar todas as peças** removem as alterações em memória. Use **Salvar ajustes** para manter a edição ou a restauração após recarregar.

## Armazenamento

A chave de aparelho `athlas-visual-armaduras` fica em `DEVICE_KEYS`. O mesmo ajuste visual vale para as cinco aventuras neste navegador. O editor usa os grupos existentes da 03A e mantém os dados de equipamento intactos.

**Exportar JSON** mostra os ajustes atuais, inclusive alterações ainda sem salvar. O formato inclui apenas diferenças em relação aos valores originais. Salvar sem diferenças remove a chave.

```json
{"athlas":"visual-armaduras","v":1,"pecas":{"1.peitoral":{"x":0.025,"osso":"Spine1"},"7.botas":{"escala":1.05},"golem.capacete":{"ry":5}}}
```
