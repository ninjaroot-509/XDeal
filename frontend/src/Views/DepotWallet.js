import React, { useState, useEffect, useRef } from 'react'
import Options from './Options'
import request from '../Components/Common/HttpRequests'
import { getUser, getToken } from '../Components/Common/Auth/Sessions'
import axios from 'axios'
import { useToasts } from 'react-toast-notifications';

const DepotWallet = () => {
    const user = getUser()
    const token = getToken()
    // const userId = user.id

    const [wallet, setWallet] = useState([])
    const [load, setLoad] = useState(false)
    const [montant, setMontant] = useState('')
    const [temp, setTemp] = useState(0)
    const { addToast } = useToasts()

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

    const handleChange = (ev) => {
        if (ev.target.name === 'montant') setMontant(ev.target.value)
    }
    const handleSubmitClick = (ev) => {
        ev.preventDefault()

        const config = { headers: { 'Content-Type': 'application/json' } }
        if (token) config.headers['Authorization'] = `Token ${token}`
        if (montant !== undefined) {
            if (montant >= 1) {
                setLoad(true)
                axios.post(`http://localhost:8000/api/depot/`, JSON.stringify({montant: montant}), config)
                .then(res => {
                    setLoad(false)
                    window.location.assign(res.data.site)
                })
                .catch(err => {
                    setLoad(false)
                    addToast("Oupps une erreur s'est produite! " + err, {appearance: 'error', autoDismiss: true})
                })
            } else {
                addToast("il faut mettre un montant valide! ", {appearance: 'error', autoDismiss: true})
            }
        } else {
            addToast("il faut mettre le montant! ", {appearance: 'error', autoDismiss: true})
        }
        
    }
    
    return (
        <section className="absolute">
            <div className="rounded-lg d-block d-sm-flex">
                <Options depo={true}/>
                <div className="tab-content p-4 p-md-5">
                    <div className="tab-pane fade show active">
                        <h3 className="mb-4">Recharger {user.username} wallet's</h3>
                        <p className="alert alert-warning">
                            Entrer la quantité de Gourdes que vous souhaitez recharger<br />
                            <b>N.B: immédiatement que vous aurez cliqué sur le bouton ci-dessous la demande vous redirigera sur le sdk moncash pour payer</b> <b style={{color: 'green'}}>Cliquez ici pour plus d'informations!!</b>
                        </p>
                        {/* <div className="row" ref={scroolsec}>
                            <div className="col-md-12">
                                <div className="form-group">
                                    <label>Montant</label>
                                    <input type="number" className="form-control" name='montant' onChange={handleChange} placeholder="EX: 1000"/>
                                </div>
                            </div>
                        </div> */}
                        <div className="row" ref={scroolsec}>
                            <div className="col-md-12">
                                <div className="alert alert-danger">ce processus est maintenant hors service</div>
                            </div>
                        </div>

                        <div>
                            <button onClick={handleSubmitClick} disabled={load} className="btn btn-primary btn-lg btn-block">Continuer</button>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    )
}

export default DepotWallet

