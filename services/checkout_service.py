from domain import Estado
from services.impresion_service import ImpresionService
from services.pago_service import PagoService
from services.pedido_service import PedidoService
from services.visualizacion_service import VisualizacionService


class CheckoutService:
    def __init__(
        self,
        pedidoService: PedidoService,
        pagoService: PagoService,
        impresionService: ImpresionService,
        visualizacionService: VisualizacionService,
    ):
        self.pedidoService = pedidoService
        self.pagoService = pagoService
        self.impresionService = impresionService
        self.visualizacionService = visualizacionService

    def pagarPedido(self, idPedido: int, metodoPago: str) -> dict:
        pedido = self.pedidoService.devolverPedido(idPedido)
        if not pedido:
            raise LookupError("Pedido no encontrado")

        if pedido.estado != Estado.SinAceptar:
            raise ValueError("Solo se puede pagar un pedido en estado SinAceptar")

        pago_exitoso = self.pagoService.procesarPago(pedido.idPedido, pedido.total)
        if not pago_exitoso:
            raise ValueError("Transaccion declinada")

        self.pedidoService.cambiarEstado(pedido.idPedido, Estado.Confirmado)
        self.visualizacionService.actualizarPantalla(pedido.idPedido, Estado.Confirmado)
        self.impresionService.enviarImprimirTicketPago(pedido.idPedido)
        self.impresionService.enviarImprimirComanda(pedido.idPedido)

        return {
            "status": "Pago aprobado por POSNET",
            "idPedido": pedido.idPedido,
        }

    def pagarDiferenciaPedido(self, idPedido: int, metodoPago: str, diferencia: float) -> dict:
        pedido = self.pedidoService.devolverPedido(idPedido)
        if not pedido:
            raise LookupError("Pedido no encontrado")

        if pedido.estado != Estado.Confirmado:
            raise ValueError("Solo se puede pagar diferencia de un pedido Confirmado")

        if diferencia <= 0:
            raise ValueError("La diferencia a pagar debe ser mayor a 0")

        pago_exitoso = self.pagoService.procesarPago(pedido.idPedido, diferencia)
        if not pago_exitoso:
            raise ValueError("Transaccion declinada")

        self.impresionService.enviarImprimirTicketPago(pedido.idPedido)

        return {
            "status": "Pago de diferencia aprobado",
            "idPedido": pedido.idPedido,
            "diferencia_pagada": diferencia,
        }
