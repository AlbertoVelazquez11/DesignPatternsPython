# Composite (Estructural)

## Intencion
Componer objetos en estructuras de arbol para representar jerarquias parte-todo,
y tratar objetos simples y compuestos de manera uniforme.

## Cuando usarlo
- Cuando modelas estructuras jerarquicas (carpetas, menus, componentes UI).
- Cuando el cliente debe operar igual sobre hojas y contenedores.

## Estructura en este ejemplo
- Component: `FileSystemNode`
- Leaf: `FileLeaf`
- Composite: `FolderComposite`

## Ejecutar
```bash
python -m design_patterns.structural.composite.example
```
