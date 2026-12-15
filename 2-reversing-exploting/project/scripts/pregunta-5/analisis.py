"""Lector estático de la muestra de la práctica. No carga el ensamblado."""
import sys
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes

pe = dnfile.dnPE('rasnom.danger2')
tables = pe.net.mdtables
methods = {}
for cls in tables.TypeDef:
    for item in cls.MethodList:
        methods[f'{cls.TypeName}.{item.row.Name}'] = item.row

def body(name):
    row = methods[name]
    return read_method_body_from_bytes(pe.get_data(row.Rva, 9000)).instructions

def operand(token):
    if not hasattr(token, 'table'):
        return '' if token is None else str(token)
    if token.table == 112:
        return repr(pe.net.user_strings.get(token.rid).value)
    row = tables.tables[token.table].rows[token.rid-1]
    return str(getattr(row, 'Name', getattr(row, 'TypeName', '?')))

def display(name, spans):
    print(f'{name}   RVA 0x{methods[name].Rva:04X}   (CIL, extracto)')
    for op in body(name):
        if any(lo <= op.offset <= hi for lo, hi in spans):
            arg = operand(op.operand)
            if op.opcode.name.startswith('br'):
                arg = f'{op.operand:04X}'
            print(f'  {op.offset:04X}   {op.opcode.name:11} {arg}')

def literal(name, offset):
    op = next(o for o in body(name) if o.offset == offset)
    assert op.opcode.name == 'ldstr'
    return pe.net.user_strings.get(op.operand.rid).value

def test():
    # Comparación independiente, sin invocar ningún método del ensamblado.
    assert literal('Pay.CreatePath', 0x4d) == literal('Pay.GetPassword', 0x19) == '\\password.txt'
    key = literal('Create.CreatePass', 0x14)
    with open('/tmp/password.txt', 'w') as f:
        f.write(key + '\n')
    ops = body('Pay.button1_Click')
    branch = next(o for o in ops if o.offset == 0x25)
    assert branch.opcode.name == 'brfalse'
    print('Prueba independiente | primera linea de /tmp/password.txt')
    for candidate in (key[:-1], key):
        with open('/tmp/password.txt') as f:
            match = candidate == f.readline().rstrip('\r\n')
        pc = branch.offset + branch.size if match else branch.operand
        msg = next(o for o in ops if o.offset >= pc and o.opcode.name == 'ldstr')
        print(f'{candidate:10}  {str(match):5}  -> {msg.offset:04X}  {operand(msg.operand)}')

mode = sys.argv[1]
if mode == 'tipos':
    print('PE Machine:', hex(pe.FILE_HEADER.Machine), ' CLR flags:', hex(pe.net.struct.Flags))
    for cls in tables.TypeDef:
        print(f'{cls.TypeName!s:18} {len(cls.MethodList):2} metodos')
elif mode == 'metodos':
    for name in sys.argv[2:]:
        cls = next(t for t in tables.TypeDef if str(t.TypeName) == name)
        for ref in cls.MethodList:
            print(f'{ref.row_index:2}  {name:7} {ref.row.Name!s:22} RVA 0x{ref.row.Rva:04X}')
elif mode == 'boton':
    display('Pay.button1_Click', [(0xe,0x35),(0x122,0x12c)])
elif mode == 'lectura':
    display('Pay.GetPassword', [(0xd,0x32),(0x3a,0x3c),(0x49,0x4a)])
elif mode == 'origen':
    display('Pay.CreatePath', [(0x29,0x33),(0x4c,0x57),(0x8a,0x9c)])
elif mode == 'clave':
    display('Create.CreatePass', [(0xc,0x1f)])
elif mode == 'prueba':
    test()
else:
    raise SystemExit('Modo desconocido')
