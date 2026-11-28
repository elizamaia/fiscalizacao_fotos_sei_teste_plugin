# -*- coding: utf-8 -*-
"""
Classe principal do Plugin QGIS (Provedor de Processamento).
"""

from qgis.core import QgsApplication
from .provider import FiscalizacaoFotosSeiTesteProvider


class FiscalizacaoFotosSeiTestePlugin:
    def __init__(self, iface):
        self.iface = iface
        self.provider = None

    def initProcessing(self):
        self.provider = FiscalizacaoFotosSeiTesteProvider()
        QgsApplication.processingRegistry().addProvider(self.provider)

    def initGui(self):
        self.initProcessing()

    def unload(self):
        if self.provider:
            QgsApplication.processingRegistry().removeProvider(self.provider)
