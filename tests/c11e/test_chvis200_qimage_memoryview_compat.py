from __future__ import annotations
import ast, copy, hashlib, pathlib, types, importlib.util, tempfile, sys

class Guard(ast.NodeTransformer):
    def __init__(self): self.count=0
    def visit_Call(self,node):
        node=self.generic_visit(node)
        if isinstance(node.func,ast.Attribute) and node.func.attr=='setsize':
            self.count+=1
            guard=ast.Call(func=ast.Name(id='hasattr',ctx=ast.Load()),args=[copy.deepcopy(node.func.value),ast.Constant(value='setsize')],keywords=[])
            return ast.copy_location(ast.BoolOp(op=ast.And(),values=[guard,node]),node)
        return node

def transformed(source):
    tree=ast.parse(source)
    g=Guard(); tree=g.visit(tree); ast.fix_missing_locations(tree)
    return compile(tree,'<qimage-compat-test>','exec'),g.count,tree

class LegacyPointer:
    def __init__(self,data): self.data=data; self.size=None
    def setsize(self,n): self.size=n
    def __bytes__(self): return self.data[:self.size]

def test_memoryview_skips_setsize():
    src='def read(ptr,size):\n    ptr.setsize(size)\n    return bytes(ptr)\n'
    code,count,_=transformed(src); ns={}; exec(code,ns)
    data=memoryview(bytearray(b'abcdef'))
    assert count==1 and ns['read'](data,6)==b'abcdef'

def test_legacy_pointer_still_sets_size():
    src='def read(ptr,size):\n    ptr.setsize(size)\n    return bytes(ptr)\n'
    code,count,_=transformed(src); ns={}; exec(code,ns)
    p=LegacyPointer(b'abcdef')
    assert count==1 and ns['read'](p,4)==b'abcd' and p.size==4

def test_all_five_calls_guarded():
    src='''\ndef rgb(p,n):\n    p.setsize(n)\n    return bytes(p)\ndef rgba(p,n):\n    p.setsize(n)\n    return bytes(p)\ndef alpha(p,n):\n    p.setsize(n)\n    return memoryview(p)\ndef mask(s,d,n):\n    s.setsize(n); d.setsize(n)\n    return bytes(s),bytes(d)\n'''
    code,count,tree=transformed(src); ns={}; exec(code,ns)
    assert count==5
    mv=memoryview(bytearray(b'123456'))
    assert ns['rgb'](mv,6)==b'123456'
    assert ns['rgba'](mv,6)==b'123456'
    assert bytes(ns['alpha'](mv,6))==b'123456'
    assert ns['mask'](mv,mv,6)==(b'123456',b'123456')

def test_source_file_unchanged():
    source='def f(p,n):\n    p.setsize(n)\n'
    before=hashlib.sha256(source.encode()).hexdigest()
    code,count,_=transformed(source)
    after=hashlib.sha256(source.encode()).hexdigest()
    assert count==1 and before==after

def test_fractional_or_non_buffer_object_does_not_get_silently_modified():
    src='def read(ptr,size):\n    ptr.setsize(size)\n    return bytes(ptr)\n'
    code,count,_=transformed(src); ns={}; exec(code,ns)
    try: ns['read']('not-buffer',4)
    except TypeError: pass
    else: raise AssertionError('non-buffer must retain its TypeError')

def test_actual_runner_patch_helper():
    test_path=pathlib.Path(__file__).resolve()
    runner_rel=pathlib.Path('tools')/'c11d'/'e6'/'c11e_smoke18_g4_resume_runner_chvis200_v1.py'
    runner_path=None
    # Support both execution from the package's standalone test and from an installed checkout.
    for parent in (test_path.parent, *test_path.parents):
        candidate=parent/runner_rel
        if candidate.is_file():
            runner_path=candidate
            break
        candidate=parent/'payload'/runner_rel
        if candidate.is_file():
            runner_path=candidate
            break
    if runner_path is None:
        raise AssertionError('CHVIS200_RUNNER_FIXTURE_NOT_FOUND')
    spec=importlib.util.spec_from_file_location('chvis200_runner_test_module',runner_path)
    mod=importlib.util.module_from_spec(spec); sys.modules[spec.name]=mod; spec.loader.exec_module(mod)
    temp=pathlib.Path(tempfile.mkdtemp(prefix='chvis200_qimage_ast_'))
    fake_path=temp/'fake_compositor.py'
    fake_source='''\ndef rgb(p,n):\n    p.setsize(n)\n    return bytes(p)\ndef rgba(p,n):\n    p.setsize(n)\n    return bytes(p)\ndef alpha(p,n):\n    p.setsize(n)\n    return memoryview(p)\ndef mask(s,d,n):\n    s.setsize(n); d.setsize(n)\n    return bytes(s),bytes(d)\n'''
    fake_path.write_text(fake_source,encoding='utf-8')
    fake=types.ModuleType('fake_compositor'); fake.__file__=str(fake_path)
    before=hashlib.sha256(fake_path.read_bytes()).hexdigest()
    count=mod.patch_compositor_qimage_memoryview_compat(fake)
    after=hashlib.sha256(fake_path.read_bytes()).hexdigest()
    assert count==5 and before==after and fake.__chvis200_qimage_memoryview_compat__['source_file_mutated'] is False
    mv=memoryview(bytearray(b'123456'))
    assert fake.rgb(mv,6)==b'123456' and fake.rgba(mv,6)==b'123456'
    assert bytes(fake.alpha(mv,6))==b'123456' and fake.mask(mv,mv,6)==(b'123456',b'123456')
    legacy=LegacyPointer(b'abcdef')
    assert fake.rgb(legacy,4)==b'abcd' and legacy.size==4
    import shutil; shutil.rmtree(temp)

if __name__=='__main__':
    tests=[test_memoryview_skips_setsize,test_legacy_pointer_still_sets_size,test_all_five_calls_guarded,test_source_file_unchanged,test_fractional_or_non_buffer_object_does_not_get_silently_modified,test_actual_runner_patch_helper]
    for t in tests: t()
    print(f'CHVIS200_QIMAGE_AST_TESTS=PASS; {len(tests)}/{len(tests)}')
