import React, { useState, useEffect, useRef } from 'react'
import Options from './Options'
import request from '../Components/Common/HttpRequests'
import { getUser, getToken } from '../Components/Common/Auth/Sessions'
import axios from 'axios'
import InputRange from 'react-input-range';
import { useToasts } from 'react-toast-notifications';
import 'react-input-range/lib/css/index.css';

const Convertir = () => {
    const token = getToken()
    const [temp, setTemp] = useState(0)
    const [wallet, setWallet] = useState([])
    
    const [montant, setMontant] = useState('')
    const Pmontant = wallet.montant
    const { addToast } = useToasts()
    const [loading, setLoading] = useState(false)

    const [action, setAction] = useState(true)
    const scroolsec = useRef(null)

    const executeScroll = () => {
        scroolsec.current.scrollIntoView()
    }

    useEffect(() => {
        if (action) {
            executeScroll()
            setAction(false)
        }
    })

    useEffect(()=>{
        setInterval(()=>{
            setTemp((prevTemp)=>prevTemp+1)
        }, 5000)
    }, [])

    useEffect(()=>{
        getwallet()
    }, [temp])

    const getwallet = () => {
        if (getUser()) {
            request.getWallet().then(res => setWallet(res))
        }
    }

    const handleSubmitClick = (ev) => {
        ev.preventDefault()

        let formData = new FormData()
        formData.append('montantconver', montant)
        const config = { headers: { 'Content-Type': 'application/json' } }
        if (token) config.headers['Authorization'] = `Bearer ${token}`
        if (montant !== undefined) {
            if (montant >= 1 && Pmontant >= 1) {
                setLoading(true)
                axios.post(`http://localhost:8000/api/wallet/`, formData, config)
                .then(res => {
                    setLoading(false)
                    addToast("Votre demande a ete effectuez avec succes!", {appearance: 'success', autoDismiss: true})
                })
                .catch(err => {
                    setLoading(false)
                    addToast("Oupps une erreur s'est produite! " + err, {appearance: 'error', autoDismiss: true})
                })
            } else{
                addToast("Veuillez etre sur d'avoir choisi un chiffre valide! ou votre solde est insuffisante", {appearance: 'warning', autoDismiss: true})
            }
        } else {
            addToast("vous devrier choisir un montant pour convertir, Merci!", {appearance: 'error', autoDismiss: true})
        }
    }
    return (
        <section className="absolute">
            <div className="rounded-lg d-block d-sm-flex">
                <Options conv={true}/>
                <div className="tab-content p-4 p-md-5">
                    <div className="tab-pane fade show active">
                        <h3 className="mb-4">Convertir gourdes en coins</h3>
                        <p className="alert alert-warning">
                            Faites glisser votre doigt pour sélectionner la quantité de Gourdes que vous souhaitez convertir<br />
                            <b>N.B: pour 1 Gourde vous aurez 10 coins,</b> <b style={{color: 'green'}}>Ex: 50Gdes = 500coins</b>
                        </p>
                        <hr/>
                        <div className="row" ref={scroolsec}>
                            <div className="col-md-12">
                                <InputRange
                                    maxValue={Math.round(Pmontant)}
                                    minValue={0}
                                    value={Math.round(montant)}
                                    onChange={value => setMontant(value)} />
                            </div>
                        </div>
                        <br/>
                        <div>
                            <button onClick={handleSubmitClick} disabled={loading} className="btn btn-primary btn-lg btn-block">sauvegarder</button>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    )
}

export default Convertir