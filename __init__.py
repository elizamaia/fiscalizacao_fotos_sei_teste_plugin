# -*- coding: utf-8 -*-
"""
Inicialização do Plugin Fiscalização Fotos SEI Teste Plugin.
"""

def classFactory(iface):
    from .plugin import FiscalizacaoFotosSeiTestePlugin
    return FiscalizacaoFotosSeiTestePlugin(iface)
