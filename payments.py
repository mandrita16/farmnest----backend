# routes/payments.py
# Full Razorpay integration — ported from Express server.js into FastAPI
import hmac
import hashlib
import time
import json
import razorpay
from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel
from typing import Optional

from core.config import settings
from core.security import get_current_user

router = APIRouter(prefix="/payments", tags=["payments"])


def get_razorpay_client():
    if not settings.RAZORPAY_KEY_ID or not settings.RAZORPAY_KEY_SECRET:
        raise HTTPException(
            status_code=503,
            detail="Razorpay not configured. Set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET in .env"
        )
    return razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


class CustomerDetails(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None

class CreateOrderIn(BaseModel):
    amount: float
    currency: str = "INR"
    receipt: Optional[str] = None
    customer_details: Optional[CustomerDetails] = None

class VerifyPaymentIn(BaseModel):
    razorpayOrderId: str
    razorpayPaymentId: str
    razorpaySignature: str

class RefundIn(BaseModel):
    paymentId: str
    amount: Optional[float] = None
    reason: Optional[str] = "Customer requested refund"

class CaptureIn(BaseModel):
    paymentId: str
    amount: float


# POST /payments/create-order
@router.post("/create-order")
async def create_order(body: CreateOrderIn, current_user: dict = Depends(get_current_user)):
    if body.amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid amount")
    client = get_razorpay_client()
    receipt = body.receipt or f"REC_{int(time.time() * 1000)}"
    options = {
        "amount": int(round(body.amount)),
        "currency": body.currency,
        "receipt": receipt,
        "customer_notify": 1,
        "notes": {
            "customerEmail": body.customer_details.email if body.customer_details else "",
            "customerPhone": body.customer_details.phone if body.customer_details else "",
        },
    }
    try:
        order = client.order.create(data=options)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Razorpay order creation failed: {str(e)}")
    return {
        "success": True,
        "razorpayOrderId": order["id"],
        "customerId": order.get("customer_id"),
        "receipt": order["receipt"],
        "amount": order["amount"],
        "currency": order["currency"],
        "key_id": settings.RAZORPAY_KEY_ID,
    }


# POST /payments/verify-payment
@router.post("/verify-payment")
async def verify_payment(body: VerifyPaymentIn, current_user: dict = Depends(get_current_user)):
    if not all([body.razorpayOrderId, body.razorpayPaymentId, body.razorpaySignature]):
        raise HTTPException(status_code=400, detail="Missing payment verification details")
    message = f"{body.razorpayOrderId}|{body.razorpayPaymentId}"
    expected_signature = hmac.new(
        settings.RAZORPAY_KEY_SECRET.encode("utf-8"),
        message.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    if expected_signature != body.razorpaySignature:
        raise HTTPException(status_code=400, detail="Payment signature verification failed")
    client = get_razorpay_client()
    try:
        payment = client.payment.fetch(body.razorpayPaymentId)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch payment: {str(e)}")
    if payment["status"] != "captured":
        raise HTTPException(status_code=400, detail=f"Payment not captured. Status: {payment['status']}")
    return {
        "success": True,
        "message": "Payment verified successfully",
        "paymentId": body.razorpayPaymentId,
        "orderId": body.razorpayOrderId,
        "amount": payment["amount"],
        "currency": payment["currency"],
        "status": payment["status"],
    }


# GET /payments/status/{payment_id}
@router.get("/status/{payment_id}")
async def payment_status(payment_id: str, current_user: dict = Depends(get_current_user)):
    client = get_razorpay_client()
    try:
        payment = client.payment.fetch(payment_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch payment: {str(e)}")
    return {
        "success": True,
        "paymentId": payment["id"],
        "amount": payment["amount"],
        "currency": payment["currency"],
        "status": payment["status"],
        "method": payment.get("method"),
        "createdAt": payment.get("created_at"),
    }


# POST /payments/capture
@router.post("/capture")
async def capture_payment(body: CaptureIn, current_user: dict = Depends(get_current_user)):
    client = get_razorpay_client()
    try:
        payment = client.payment.capture(body.paymentId, int(round(body.amount)))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Capture failed: {str(e)}")
    return {"success": True, "paymentId": payment["id"], "status": payment["status"], "amount": payment["amount"]}


# POST /payments/refund
@router.post("/refund")
async def refund_payment(body: RefundIn, current_user: dict = Depends(get_current_user)):
    client = get_razorpay_client()
    refund_data = {"notes": {"reason": body.reason}}
    if body.amount:
        refund_data["amount"] = int(round(body.amount))
    try:
        refund = client.payment.refund(body.paymentId, refund_data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Refund failed: {str(e)}")
    return {"success": True, "refundId": refund["id"], "amount": refund["amount"], "status": refund["status"]}


# POST /payments/webhook
@router.post("/webhook")
async def razorpay_webhook(request: Request):
    body_bytes = await request.body()
    received_signature = request.headers.get("X-Razorpay-Signature", "")
    if settings.RAZORPAY_WEBHOOK_SECRET:
        expected = hmac.new(
            settings.RAZORPAY_WEBHOOK_SECRET.encode("utf-8"),
            body_bytes,
            hashlib.sha256,
        ).hexdigest()
        if expected != received_signature:
            raise HTTPException(status_code=400, detail="Invalid webhook signature")
    payload = json.loads(body_bytes)
    event = payload.get("event")
    if event == "payment.captured":
        p = payload["payload"]["payment"]["entity"]
        print(f"Payment captured: {p['id']} Rs.{p['amount']/100}")
    elif event == "payment.failed":
        p = payload["payload"]["payment"]["entity"]
        print(f"Payment failed: {p['id']}")
    elif event == "refund.created":
        r = payload["payload"]["refund"]["entity"]
        print(f"Refund created: {r['id']} Rs.{r['amount']/100}")
    return {"status": "ok"}
