# -*- coding: utf-8 -*-
"""
Provedor de Processamento do QGIS para os algoritmos de Fiscalização Fotos SEI Teste Plugin.
"""

import os
from qgis.core import QgsProcessingProvider
from qgis.PyQt.QtGui import QIcon
from .algorithms.verificacao_epsg import VerificacaoEpsgImagens2
from .algorithms.verificacao_atitude import AnaliseQualidadeVooVetor2


class FiscalizacaoFotosSeiTesteProvider(QgsProcessingProvider):
    def __init__(self):
        super().__init__()

    def unload(self):
        pass

    def loadAlgorithms(self):
        self.addAlgorithm(VerificacaoEpsgImagens2())
        self.addAlgorithm(AnaliseQualidadeVooVetor2())

    def id(self):
        return 'fiscalizacao_fotos_sei_teste'

    def name(self):
        return self.tr('Fiscalização Fotos SEI Teste Plugin')

    def longName(self):
        return self.name()

    def icon(self):
        icon_path = os.path.join(os.path.dirname(__file__), 'icon.png')
        if os.path.exists(icon_path):
            return QIcon(icon_path)
        return super().icon()
